#!/usr/bin/env python3
"""Dựng video từ một thư mục có script.json (lời thoại) và canh.py (hình từng cảnh).

  python scripts/lam-video.py THU_MUC                 # làm trọn: giọng đọc rồi dựng video
  python scripts/lam-video.py THU_MUC --buoc giong    # chỉ tạo giọng đọc
  python scripts/lam-video.py THU_MUC --anh 3,20,35   # xuất ảnh tĩnh để kiểm tra (cần có giọng trước)
  python scripts/lam-video.py THU_MUC --buoc dung     # chỉ dựng hình và ghép tiếng

Kết quả: THU_MUC/video.mp4
"""
import argparse, os, re, shutil, subprocess, sys
from pathlib import Path

GOI = Path(__file__).resolve().parent.parent


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("thu_muc", type=Path)
    ap.add_argument("--buoc", choices=["tat-ca", "giong", "dung"], default="tat-ca")
    ap.add_argument("--anh", help="các mốc giây trong video thành phẩm, cách nhau bằng dấu phẩy; ảnh lưu thành st_*.jpg")
    ap.add_argument("--che", action="store_true", help="dùng với --anh: phủ đỏ những vùng bị giao diện TikTok che")
    ap.add_argument("--toi-da", type=float, default=60, help="độ dài tối đa của video, tính bằng giây (mặc định 60)")
    a = ap.parse_args()
    d = a.thu_muc.resolve()
    for f in ("script.json", "canh.py"):
        if not (d / f).exists():
            sys.exit(f"Thiếu {d / f}. Xem mẫu trong thư mục vi-du.")
    if not shutil.which("ffmpeg"):
        sys.exit("Chưa cài ffmpeg. Xem README.md.")
    env = {**os.environ, "GOI_SKILL": str(GOI), "THU_MUC_VIDEO": str(d), "PYTHONUTF8": "1",
           "PYTHONPATH": str(GOI / "scripts"), "HF_HUB_DISABLE_XET": "1", **({"CHE": "1"} if a.che else {})}

    def py(script, *args):
        subprocess.run([sys.executable, str(script), *map(str, args)], env=env, check=True)

    s = GOI / "scripts"
    if subprocess.run([sys.executable, str(s / "loc_tu.py"), str(d)], env=env).returncode:
        sys.exit("Còn từ nhạy cảm. Sửa script.json hoặc canh.py theo danh sách phía trên rồi chạy lại.")
    if a.anh:
        py(d / "canh.py", "-", a.anh)
        return
    if a.buoc != "dung": py(s / "soat_kich_ban.py", d)     # chỉ nhắc, không chặn
    if a.buoc != "dung":
        for sub in ("vo_raw", "vo"):
            (d / sub).mkdir(exist_ok=True)
        print("Đang tạo giọng đọc (lần đầu sẽ tải model)...", flush=True)
        n = 2 if (os.cpu_count() or 1) >= 4 else 1   # hai tiến trình chạy song song cho nhanh
        ps = [subprocess.Popen([sys.executable, str(s / "vn_duo2.py"), str(d), f"{k}/{n}"], env=env) for k in range(n)]
        if any([p.wait() for p in ps]):
            sys.exit("Lỗi khi tạo giọng đọc, xem thông báo phía trên.")
        py(s / "post_vo.py", d)
    if a.buoc != "giong":
        if not (d / "durs.json").exists():
            sys.exit("Chưa có giọng đọc. Chạy --buoc giong trước.")
        import json
        dai = json.loads((d / "durs.json").read_text()); tong = sum(map(sum, dai)) + .16 * sum(len(c) - 1 for c in dai) + .18 * len(dai) + .9
        print(f"Lời thoại và khoảng nghỉ tối thiểu: {tong:.1f} giây (chưa tính NGHI trong canh.py)", flush=True)
        if tong > a.toi_da: sys.exit(f"Quá {a.toi_da:.0f} giây. Cắt bớt câu trong script.json, không tua nhanh.")
        print("Đang vẽ hình...", flush=True)
        py(d / "canh.py", d / "hinh.mp4")
        py(s / "music4.py", d)
        py(s / "sfx_mix4.py", d)   # ra am.wav: giọng, hiệu ứng, nhạc đã trộn
        # nâng cả bài lên cùng một mức, KHÔNG dùng loudnorm động vì nó kéo to đoạn nghỉ làm hiệu ứng át lời thoại
        r = subprocess.run(["ffmpeg", "-hide_banner", "-i", d / "am.wav", "-af", "loudnorm=print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
        tang = -14 - float(re.search(r'"input_i" : "([-\d.]+)"', r)[1])
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", d / "hinh.mp4", "-i", d / "am.wav",
                        "-af", f"volume={tang:.2f}dB,alimiter=limit=0.8:level=false,aresample=44100", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", d / "video.mp4"], check=True)
        that = json.loads((d / "timeline.json").read_text())["total"]
        if that > a.toi_da: sys.exit(f"Video dài {that:.1f} giây, quá {a.toi_da:.0f}. Giảm NGHI trong canh.py hoặc cắt bớt câu rồi dựng lại.")
        print(f"Xong: {d / 'video.mp4'}")


if __name__ == "__main__":
    main()
