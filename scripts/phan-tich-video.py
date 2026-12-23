#!/usr/bin/env python3
"""Đo nhịp của video mẫu (hoặc video mình làm) để học. Chạy sau tai-video-tiktok.py.

  python scripts/phan-tich-video.py tiktok-tai-ve/*.mp4 -o hoc/2026-12-22

Mỗi video ra: bảng ảnh 1 giây một khung (*_1.jpg, *_2.jpg...) và một dòng số trong so-lieu.md: chữ mỗi giây, khoảng nghỉ, độ dài mỗi cảnh, tỉ lệ thích, bình luận, chia sẻ.
Lời lấy từ .vtt cạnh file mp4; không có .vtt thì chỉ đo hình."""
import argparse, json, re, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def lam(f, ra):
    dai = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True, check=True).stdout)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-vf", "fps=1,scale=216:-1,tile=9x3:padding=3", str(ra / f"{f.stem}_%d.jpg")], check=True)
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(f), "-an", "-vf", "scale=270:-1,select='gt(scene,0.2)',showinfo", "-f", "null", "-"], capture_output=True, text=True).stderr
    cat = [float(x) for x in re.findall(r"pts_time:([\d.]+)", log)]; canh = [b - a for a, b in zip([0] + cat, cat + [dai])]
    r = {"video": f.stem, "dài": f"{dai:.0f}s", "số cảnh": len(canh), "cảnh trung bình": f"{dai / len(canh):.1f}s", "cảnh dài nhất": f"{max(canh):.0f}s"}
    v = f.with_suffix(".vtt")
    if v.exists():
        g = lambda s: sum(float(x) * 60 ** k for k, x in enumerate(reversed(s.split(":"))))
        c = [(g(a), g(b), t) for a, b, t in re.findall(r"([\d:.]+) --> ([\d:.]+)[^\n]*\n(.+)", v.read_text(encoding="utf-8"))]
        if c:
            n = sum(len(t.split()) for *_, t in c); nghi = [max(0, b[0] - a[1]) for a, b in zip(c, c[1:])]
            r |= {"số chữ": n, "chữ/giây": f"{n / dai:.1f}", "chữ/cụm": f"{n / len(c):.0f}", "nghỉ giữa cụm": f"{sum(nghi) / max(1, len(nghi)):.2f}s"}
    j = f.with_suffix(".json")
    if j.exists():
        m = json.loads(j.read_text(encoding="utf-8")); x = m.get("views") or 0
        r |= {"lượt xem": f"{x:,}".replace(",", ".")} | ({k: f"{(m.get(q) or 0) / x:.2%}" for k, q in (("thích", "likes"), ("bình luận", "comments"), ("chia sẻ", "shares"))} if x else {})
    return r


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video", type=Path, nargs="+"); ap.add_argument("-o", "--ra", type=Path, default=Path("hoc"))
    a = ap.parse_args(); a.ra.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as p: ds = list(p.map(lambda f: lam(f, a.ra), a.video))
    cot = list(dict.fromkeys(k for r in ds for k in r))
    md = "\n".join(["| " + " | ".join(cot) + " |", "|" + "---|" * len(cot)] + ["| " + " | ".join(str(r.get(k, "")) for k in cot) + " |" for r in ds])
    (a.ra / "so-lieu.md").write_text(md + "\n", encoding="utf-8"); print(md)
