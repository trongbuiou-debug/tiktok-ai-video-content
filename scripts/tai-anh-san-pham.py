#!/usr/bin/env python3
"""Tải thông tin và ảnh thật của sản phẩm TikTok Shop từ link chia sẻ.

  python3 tai-anh-san-pham.py LINK -o video/ten-san-pham

Lưu THU_MUC/anh/sp_01.png... và THU_MUC/san-pham.json (tên, mã, link gốc, video liên quan).
Link chia sẻ (vt.tiktok.com/...) mang sẵn tên và ảnh bìa, nên vẫn lấy được khi trang sản phẩm đòi đăng nhập.
Cần mở mạng tới máy chủ ảnh TikTok Shop, thường là p16-oec-sg.ibyteimg.com.
"""
import argparse, importlib.util, io, json, re, subprocess, sys
from pathlib import Path
from urllib.parse import parse_qs, urlparse
if importlib.util.find_spec("curl_cffi") is None:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "curl_cffi"], check=True)
from curl_cffi import requests
from PIL import Image

MAY_ANH = re.compile(r"(^|\.)(ibyteimg\.com|tiktokcdn(-us)?\.com|ttcdn-us\.com)$")


def la_tiktok(u):
    p = urlparse(u); h = p.hostname or ""
    return p.scheme == "https" and (h == "tiktok.com" or h.endswith(".tiktok.com"))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("link"); ap.add_argument("-o", "--out", type=Path, default=Path("."))
    a = ap.parse_args()
    if not la_tiktok(a.link): sys.exit("Không phải link TikTok.")
    http = requests.Session(impersonate="chrome"); link = a.link
    for _ in range(4):                       # theo link rút gọn tới khi thấy thông tin sản phẩm
        if "og_info=" in link or "/product/" in link: break
        moi = http.get(link, allow_redirects=False, timeout=20).headers.get("location", "")
        if not la_tiktok(moi): break
        link = moi
    q = {k: v[0] for k, v in parse_qs(urlparse(link).query).items()}
    og = json.loads(q.get("og_info", "{}")); ma = re.search(r"/(?:product|pdp)/(?:[^/?]*/)?(\d+)", link)
    anh = [og["image"]] if og.get("image") else []
    try:                                      # trang sản phẩm: có khi cho thêm ảnh, có khi trống tùy vùng
        html = http.get(link, timeout=30).text.replace("\\u002F", "/").replace("\\/", "/")
        m = re.search(r'"product_info"\s*:\s*\{.*?"images"\s*:\s*(\[.*?\])\s*[,}]', html, re.S)
        if m: anh += re.findall(r'https://[^"\\ ]+?(?:jpeg|webp|png|image)[^"\\ ]*', m[1])
    except Exception as e:
        print(f"  Không đọc được trang sản phẩm: {str(e)[:120]}", file=sys.stderr)
    video = None
    try: video = json.loads(q.get("ec_search_share_params", "{}")).get("group_id")
    except ValueError: pass
    (a.out / "anh").mkdir(parents=True, exist_ok=True); luu, da = [], set()
    for u in anh:
        goc = u.split("~")[0]
        if goc in da or not MAY_ANH.search(urlparse(u).hostname or ""): continue
        da.add(goc)
        try:
            r = http.get(u, timeout=40); r.raise_for_status(); im = Image.open(io.BytesIO(r.content)).convert("RGB")
            f = a.out / "anh" / f"sp_{len(luu) + 1:02d}.png"; im.save(f); luu.append({"file": f"anh/{f.name}", "co": im.size})
        except Exception as e:
            print(f"  LỖI tải ảnh từ {urlparse(u).hostname}: {str(e)[:150]}", file=sys.stderr)
    tt = {"ten": og.get("title"), "ma": ma and ma[1], "link_goc": a.link, "anh": luu, "video_lien_quan": video}
    (a.out / "san-pham.json").write_text(json.dumps(tt, ensure_ascii=False, indent=2), encoding="utf-8"); print(json.dumps(tt, ensure_ascii=False, indent=2))
    if not luu: sys.exit("CHƯA CÓ ẢNH THẬT. Xin mở mạng tới máy chủ ảnh ở trên, hoặc nhờ người dùng gửi ảnh. Không tự vẽ thay rồi coi như ảnh thật.")


if __name__ == "__main__":
    main()
