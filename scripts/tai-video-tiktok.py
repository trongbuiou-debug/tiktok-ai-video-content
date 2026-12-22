#!/usr/bin/env python3
"""Tải video TikTok từ link về máy.

  python3 tai-video-tiktok.py LINK [LINK ...]        # link video, kể cả link rút gọn vt.tiktok.com
  python3 tai-video-tiktok.py -n 5 https://www.tiktok.com/@kenh   # 5 video mới nhất của kênh

Mỗi video lưu: <kenh>_<id>.mp4, .json (tiêu đề, lượt xem, thích, ...), và phụ đề .vtt nếu TikTok có.
Thử tải thẳng từ TikTok trước. Video gắn sản phẩm thường bị TikTok giấu file hình trên web,
khi đó lấy qua tikwm.com (chỉ gửi link công khai của video).
"""
import argparse, importlib.util, json, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path
from urllib.parse import urlparse

if any(importlib.util.find_spec(m) is None for m in ("yt_dlp", "curl_cffi")):
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "yt-dlp[default,curl-cffi]"], check=True)
import yt_dlp
from curl_cffi import requests

OUT = "tiktok-tai-ve"
YDL = {"quiet": True, "no_warnings": True, "noprogress": True, "retries": 2, "socket_timeout": 30}
http = requests.Session(impersonate="chrome")


def check_link(url):
    p = urlparse(url)
    host = p.hostname or ""
    if p.scheme != "https" or not (host == "tiktok.com" or host.endswith(".tiktok.com")):
        raise ValueError(f"Không phải link TikTok: {url}")


def resolve(url):
    """Đổi link rút gọn thành link đầy đủ. Không đổi được thì giữ nguyên, tikwm tự xử lý."""
    if re.search(r"/(video|photo)/\d+|/@[^/]+/?(\?|$)", url):
        return url.split("?")[0]
    try:
        loc = http.get(url, allow_redirects=False, timeout=20).headers.get("location", "")
        if re.search(r"tiktok\.com/@[^/]*/(video|photo)/\d+", loc):
            return loc.split("?")[0]
    except Exception:
        pass
    return url


def is_channel(url):
    return re.fullmatch(r"/@[^/]+/?", urlparse(url).path) is not None


def channel_links(url, n):
    with yt_dlp.YoutubeDL({**YDL, "extract_flat": True, "playlistend": n}) as y:
        return [e.get("webpage_url") or e["url"] for e in y.extract_info(url, download=False)["entries"]]


def has_picture(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=codec_name,width,height:format=duration", "-of", "json", str(path)],
                       capture_output=True, text=True)
    try:
        d = json.loads(r.stdout)
        s = d["streams"][0]
        return {"width": s["width"], "height": s["height"], "duration": round(float(d["format"]["duration"]), 1)}
    except (ValueError, KeyError, IndexError):
        return None


def page_subtitle(url, tmp):
    """Lời thoại do TikTok tự nhận dạng, ưu tiên tiếng Việt. yt-dlp không trả về phần này."""
    try:
        html = http.get(url, timeout=30).text
        m = re.search(r'id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', html, re.S)
        item = json.loads(m[1])["__DEFAULT_SCOPE__"]["webapp.video-detail"]["itemInfo"]["itemStruct"]
        subs = [s for s in item["video"].get("subtitleInfos") or [] if s.get("Format") == "webvtt"]
        # tiếng Việt trước, rồi đến bản nhận dạng gốc (ASR) trước bản dịch máy
        subs.sort(key=lambda s: (not s["LanguageCodeName"].startswith("vi"), s.get("Source") != "ASR"))
        for s in subs[:2]:
            text = http.get(s["Url"], timeout=30).content.decode("utf-8")
            if text.startswith("WEBVTT"):
                f = tmp / "sub.vtt"
                f.write_text(text, encoding="utf-8")
                return f
    except Exception as e:
        print(f"  Không lấy được phụ đề: {str(e)[:120]}", file=sys.stderr)
    return None


def from_tiktok(url, tmp):
    """Trả về (thông tin, file video hoặc None, file phụ đề hoặc None)."""
    with yt_dlp.YoutubeDL(YDL) as y:
        info = y.extract_info(url, download=False)
    meta = {"id": info["id"], "author": info.get("uploader"), "title": info.get("description") or info.get("title"),
            "upload_date": info.get("upload_date"), "views": info.get("view_count"),
            "likes": info.get("like_count"), "comments": info.get("comment_count"),
            "shares": info.get("repost_count")}
    sub = page_subtitle(url, tmp)
    video = None
    if any(f.get("vcodec") not in (None, "none") for f in info.get("formats", [])):
        try:
            # ưu tiên h264 để mọi công cụ đều đọc được
            with yt_dlp.YoutubeDL({**YDL, "format": "b[vcodec^=h264]/b", "outtmpl": str(tmp / "tt.%(ext)s")}) as y:
                y.download([url])
            video = next(tmp.glob("tt.*"), None)
        except Exception as e:
            print(f"  Tải thẳng từ TikTok lỗi: {str(e)[:150]}", file=sys.stderr)
    return meta, video, sub


def from_tikwm(url, tmp):
    """Trả về (thông tin, danh sách file). Bài dạng ảnh cho ra nhiều file ảnh."""
    for attempt in range(3):
        d = http.post("https://www.tikwm.com/api/", data={"url": url, "hd": "1"}, timeout=40).json()
        if d.get("code") == 0:
            break
        time.sleep(1.5 * (attempt + 1))  # bản miễn phí giới hạn khoảng 1 yêu cầu mỗi giây
    else:
        raise RuntimeError(f"tikwm: {d.get('msg')}")
    d = d["data"]
    meta = {"id": d["id"], "author": d.get("author", {}).get("unique_id"), "title": d.get("title"),
            "upload_date": time.strftime("%Y%m%d", time.gmtime(d["create_time"])) if d.get("create_time") else None,
            "views": d.get("play_count"), "likes": d.get("digg_count"),
            "comments": d.get("comment_count"), "shares": d.get("share_count")}
    files, errors = [], []
    if d.get("images"):
        for i, u in enumerate(d["images"], 1):
            r = http.get(u, timeout=60)
            r.raise_for_status()
            ext = {"image/png": "png", "image/webp": "webp"}.get(r.headers.get("content-type", ""), "jpg")
            f = tmp / f"anh{i:02d}.{ext}"
            f.write_bytes(r.content)
            files.append(f)
        return meta, files
    for key in ("hdplay", "play"):
        if not d.get(key):
            continue
        f = tmp / f"{key}.mp4"
        try:
            r = http.get(d[key], timeout=120)
            r.raise_for_status()
            f.write_bytes(r.content)
            if has_picture(f):
                return meta, [f]
            errors.append(f"{key}: file không có hình")
        except Exception as e:
            errors.append(f"{urlparse(d[key]).hostname}: {str(e)[:120]}")
    raise RuntimeError("Không tải được file video. " + "; ".join(errors))


def fetch(url, out):
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        meta, video, sub = {}, None, None
        try:
            meta, video, sub = from_tiktok(url, tmp)
        except Exception as e:
            print(f"  TikTok không trả thông tin: {str(e)[:150]}", file=sys.stderr)
        files, source = [video], "tiktok"
        if not (video and has_picture(video)):
            wm, files = from_tikwm(url, tmp)
            source = "tikwm"
            meta = {**wm, **{k: v for k, v in meta.items() if v is not None}}
        stem = f"{re.sub(r'[^A-Za-z0-9._-]', '', meta.get('author') or 'tiktok')}_{meta['id']}"
        out.mkdir(parents=True, exist_ok=True)
        saved = []
        for f in files:
            name = f"{stem}{f.suffix}" if len(files) == 1 else f"{stem}_{f.name}"
            shutil.copyfile(f, out / name)
            saved.append(str(out / name))
        if sub:
            shutil.copyfile(sub, out / f"{stem}.vtt")
            saved.append(str(out / f"{stem}.vtt"))
        meta.update({"url": url, "source": source, "files": saved, **(has_picture(files[0]) or {})})
        (out / f"{stem}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
        return meta


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("links", nargs="+")
    ap.add_argument("-n", type=int, default=3, help="số video mới nhất cần lấy khi gửi link kênh (mặc định 3)")
    ap.add_argument("-o", "--out", type=Path, default=Path(OUT), help=f"thư mục lưu (mặc định {OUT})")
    a = ap.parse_args()
    failed, todo = 0, []
    for link in a.links:
        try:
            check_link(link)
            u = resolve(link)
            todo += channel_links(u, a.n) if is_channel(u) else [u]
        except Exception as e:
            failed += 1
            print(f"LỖI {link}: {e}", file=sys.stderr)
    for i, u in enumerate(todo):
        if i:
            time.sleep(1.2)
        try:
            print(json.dumps(fetch(u, a.out), ensure_ascii=False, indent=2))
        except Exception as e:
            failed += 1
            print(f"LỖI {u}: {e}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
