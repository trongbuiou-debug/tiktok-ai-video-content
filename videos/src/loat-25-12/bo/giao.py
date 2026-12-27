"""giao.py NN ten-file "Tiêu đề" "#the ..." "kiểu hook" "bài học" : lưu video, nguồn, sổ, cập nhật trang kho"""
import sys, os, shutil, json, datetime, subprocess
n, ten, td, the, hook, hoc = sys.argv[1:7]; n = int(n); V = f"/home/user/loat/v{n}"; P = "/mnt/project-files"; f = f"video-{n}-{ten}.mp4"
gio = (datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) + datetime.timedelta(hours=7)); g = gio.strftime("%H:%M, %d/%m/%Y")
shutil.copyfile(f"{V}/video.mp4", f"{P}/videos/{f}"); shutil.copyfile(f"{V}/video.mp4", f"/home/user/trang/v/{n}.mp4")
S = f"{P}/videos/src/video-{n}-{ten}"; os.makedirs(S, exist_ok=True)
for q in ("canh.py", "script.json", "durs.json", "timeline.json"): shutil.copyfile(f"{V}/{q}", f"{S}/{q}")
for d in ("anh", "vo"): shutil.copytree(f"{V}/{d}", f"{S}/{d}", dirs_exist_ok=True)
J = "/home/user/trang/videos.json"; D = json.load(open(J)); L = D if isinstance(D, list) else D["videos"]; so = n - 16
giay = round(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{V}/video.mp4"])))
for m in L:
    if m["so"] == so: m.update(tt="xong", tieude=td, the=the, gio=g, video=f"v/{n}.mp4", ten=f, giay=giay); link = m.get("link")
for m in sorted(L, key=lambda m: m["so"]):
    if m["tt"] != "xong": m["tt"] = "dang"; break
json.dump(D, open(J, "w"), ensure_ascii=False, indent=1)
sc = json.load(open(f"{V}/script.json")); cau = sum(len(s) for s in sc)
def them(p, dong):
    t = open(p, encoding="utf-8").read().rstrip("\n"); open(p, "w", encoding="utf-8").write(t + "\n" + dong + "\n")
mon = next(m["mon"] for m in L if m["so"] == so)
them(f"{P}/skill-nguon/so-kich-ban.md", f"| {n} | {mon} (Nợ và Đời) | {hook} |")
them(f"{P}/skill-nguon-dang-bai/so-dang-bai.md", f"| {gio:%d/%m/%Y} | {n} {mon} | {hook.split('|')[0].strip()} \"{sc[0][0][1]}\"; tiêu đề: {td} | {the.replace('#', '').replace(' ', ', ')} | 19h đến 21h | chưa | chưa có |")
if hoc:
    p = f"{P}/skill-nguon/so-hoc.md"; t = open(p, encoding="utf-8").read(); h = "## Loạt 10 video Nợ và Đời (24/12/2026)"; so_lieu = "## Số liệu video của kênh mình"
    if h not in t: t = t.replace(so_lieu, h + "\nMỗi video rút một bài học, video sau phải áp dụng.\n\n" + so_lieu, 1)
    a, b = t.split(so_lieu, 1); open(p, "w", encoding="utf-8").write(a.rstrip("\n") + f"\n- **Video {n} ({mon}):** {hoc}\n\n" + so_lieu + b)
print(g, giay, link)
