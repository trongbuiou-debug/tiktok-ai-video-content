#!/usr/bin/env python3
"""Đổi đường dẫn trong bộ dựng Nợ và Đời cho đúng máy của bạn. Chạy một lần sau khi clone: python3 doi-duong-dan.py
Chạy lại sau mỗi lần dời thư mục repo thì clone mới rồi chạy lại. Đừng commit các file đã đổi."""
from pathlib import Path
R = Path(__file__).resolve().parent; L = f"{R}/characters/nhan-vat-moi/bo-dung/loat"
DOI = [("/mnt/project-files/skill-nguon", str(R)), ("/mnt/project-files/github-repo", str(R)), ("/mnt/project-files", str(R)), ("/home/user/loat", L), ("/home/user/lo", L)]
n = 0
for d in ("characters", "videos/src"):
    for f in (R / d).rglob("*"):
        if f.suffix not in {".py", ".sh"}: continue
        s = cu = f.read_text(encoding="utf-8")
        for a, b in DOI: s = s.replace(a, b) if a not in str(R) else s
        if s != cu: f.write_text(s, encoding="utf-8"); n += 1
print(f"Đã đổi đường dẫn trong {n} file.")
