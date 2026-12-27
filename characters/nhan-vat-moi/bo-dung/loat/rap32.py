"""rap32.py: ghép bản 32c (đèn LED xoay). Bản cũ nạp xưởng phim trực tiếp nên có bộ ghép riêng."""
import re,json,os,shutil
S_="/mnt/project-files/videos/src/video-32b-den-led-xoay"
from kich3 import cau
S=[('M0',"B phấn khích: Tắt cái đèn trần đi! Coi phòng trọ biến thành cái gì nè!"),
 ('M1',"B phấn khích: Đèn LED xoay ba trăm sáu chục độ nè! Vặn vô là quẩy! ## Đèn lét xoay ba trăm sáu chục độ nè! Vặn vô là quẩy!"),
 (6,None),(7,None),(0,"B buồn: Hồi chưa có nó, tiệc tất niên nhìn như họp tổ dân phố!"),
 (2,"B giận: Tại đèn trần rọi một màu trắng, chỗ nào cũng sáng y chang, nên cả phòng phẳng lì!"),(8,None),(9,None),(10,None),(11,None)]
K={k:i for i,(k,_) in enumerate(S) if isinstance(k,int)}
cu=json.load(open(S_+"/script.json")); O=[]; kho={open(f"{S_}/vo/{f}").read():f"{S_}/vo/{f[:-4]}" for f in os.listdir(S_+"/vo") if f.endswith(".txt")}
for i,(k,s) in enumerate(S):
    L=cu[k] if s is None else cau(s); O.append(L)
    for j,x in enumerate(L):
        key=x[2]["cx"]+"|"+x[2].get("doc",x[1]); o=f"32c/vo/{i}_{j}.wav"
        if os.path.exists(o+".txt") and open(o+".txt").read()==key: continue
        if key in kho: shutil.copy(kho[key],o); open(o+".txt","w").write(key)
        else: print("thu mới:",x[1])
json.dump(O,open("32c/script.json","w"),ensure_ascii=False)
CODE=r'''
# ---------- cảnh mới của bản 'c' ----------
def tia_nen(c, t, m1, m2, x=480, y=700):
    full(c, m1)
    for i in range(12): a = i * 30 + t * 14; q = skia.Path(); q.addPoly([skia.Point(x, y)] + [skia.Point(x + 2300 * math.cos(math.radians(a + d)), y + 2300 * math.sin(math.radians(a + d))) for d in (0, 15)], True); c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=_c4(m2)))
def tiec_(c, t, k_=1.0):                # phòng trọ lúc đèn xoay quậy
    quang(c, 60, 500, 950, "#FF2E93", .5 * k_); quang(c, 960, 800, 950, "#2E6BFF", .5 * k_); dom(c, t, 480, 900, 470, 60 * t, 1.0, 1.0, 0, hien=k_)
def M0(c, t):                           # đèn trần khóc lóc, ngón tay khổng lồ bấm cái tách, phòng biến thành sàn nhảy
    o = luc(0, "đi", 0) + .02; b = luc(0, "biến", 0) - .1
    if t < o + .12:
        m = May(c, kf(t, (0, 1.25), (.25, 1.05), (o, 1.1, em)), 540, 960, 0, [7 * math.sin(t * 57), 5 * math.cos(t * 49)]); bat = t < o
        with m.lop(1):
            tia_nen(c, t, "#FFC93C" if bat else "#1A1846", "#FF9F1C" if bat else "#221F58"); quang(c, 480, 760, 700, "#FFFFFF", .6 * bat)
            tuyp(c, 480, 800, .98, "hoang", 1 if bat else 0, t, rot=5 * math.sin(t * 26), day_=900, lx=.4, ly=1.2, noi=.7 + .3 * math.sin(t * 30))
            for s in (-1, 1):
                for i in range(2): u = (t * 1.7 + i * .5 + .3 * (s > 0)) % 1; sv(c, p_("M0 -30 Q28 10 0 30 Q-28 10 0 -30 Z", "#58C6F2", 7), 480 + s * (150 + 190 * u), 830 + 260 * u * u - 60 * u, 1.1, -s * 30)
            cong_tac_to(c, 440, 1330, .86, bat); q = 1 - em(t / max(.1, o)); tay_minh(c, 660 + 130 * q, 1560 + 130 * q, 2.1, -34, "chi", "G")
        dan_nhan(c, t, -.3, 480, 480, "ĐỪNG TẮT TUI!", mau=DO, co=112); toi_goc(c, .35); return
    if t < b:
        full(c, "#050410"); u = t - o - .12; dan_nhan(c, t, o + .12, 480, 480, "3... 2... 1...", mau="#5C6BC0", co=112)
        for i, (x, y, k, n_) in enumerate(((300, 1000, 1.25, 1), (700, 1080, 1.05, -1))): mat_toi(c, x, y, k, t, n_, 1.0 if .08 > u else 0)
        toi_goc(c, .4); return
    u = t - b; m = May(c, kf(t, (b, 1.6), (b + .22, 1.0, ra), (9, 1.07, em)), 540, 960, 0, lac(t, b, .4, 18))
    with m.lop(.6): dan(c, _tuong_hop(), 540, 800, 1.06); toi(c, .80, "#170C44"); tiec_(c, t, min(1, .3 + u * 3))
    with m.lop(1): dom_nguoi(c, t, lambda q: hai_dua(q, t, 1, "cuoi", "cuoi"), .45); ban_tiec(c, t, 1, True); chum(c, 488, 1240, -90 + 30 * math.sin(t * 3), 150, 1500, "#FF3BD8", .3)
    giay_mau(c, t, b, 480, 1000, 60, 1.2); loe_trang(c, .8 * tat(t, b, .2)); dan_nhan(c, t, b + .05, 480, 480, "THÀNH SÀN NHẢY!", mau="#FF2E93", co=104); toi_goc(c, .45)
def M1(c, t):                           # món hàng thật choán khung, chùm sáng quét khắp nơi
    v = luc(0, "vặn") - .1; m = May(c, kf(t, (0, 1.5), (.24, 1.0), (v, 1.05, em), (v + .15, 1.13), (9, 1.18, em)), 540, 960, 0, rung_(t, (.1, .4, 16), (v, .3, 10)))
    with m.lop(.6): phong_toi(c, 1500, "#2A1660", "#170E40"); quang(c, 60, 420, 900, "#FF2E93", .45); quang(c, 960, 900, 950, "#2E6BFF", .45); dom(c, t, 480, 760, 500, 60 * t, 1.0, 1.0, 0, hien=ra(t / .5))
    with m.lop(1):
        [chum(c, 480, 740, g + 16 * math.sin(t * 1.9 + g), 130, 1500, MAU_DEN[i], .45) for i, g in enumerate((-160, -128, -90, -52, -20, 22, 160))]
        den_that(c, t, 480, 900, 700 * (1 + .35 * (1 - ra(t / .2))), 3 * math.sin(t * 6.3), 1.0, sx=1 - .12 * abs(math.sin((t - v) * 9)) * tat(t, v, .9)); tia_toc(c, t, tat(t, .02, .35), 480, 760, "#FFFFFF", 520)
    neon(c, "ĐÈN LED XOAY 360°", 480, 1385, 92, "#FF4FD8", nay((t - .15) / .3)); dan(c, dong_nho("Ảnh thật của shop", 30), 480, 1470, em((t - .4) / .2)); dan_nhan(c, t, v, 480, 480, "VẶN VÔ LÀ QUẨY!", mau=VANG, chu=MUC, co=100); giay_mau(c, t, .1, 480, 1000, 50, 1.1); giay_mau(c, t, v, 480, 900, 40, 1.0)
    loe_trang(c, .85 * (1 - t / .2)); toi_goc(c, .45)
'''
s=open(S_+"/canh.py",encoding="utf-8").read()
def doi(a,b,n=1):
    global s
    if s.count(a)<1: raise SystemExit("không thấy: "+a[:70])
    s=s.replace(a,b)
s=re.sub(r"^NGHI = .*$","NGHI = {(0, 'cuoi'): .3, (1, 'cuoi'): .55, (2, 'cuoi'): .25, (3, 'cuoi'): .5, (4, 'cuoi'): .25, (5, 'cuoi'): .75, (6, 'cuoi'): .2, (7, 'cuoi'): .3, (8, 1): .1, (8, 'cuoi'): .3, (9, 'cuoi'): .75}",s,count=1,flags=re.M)
s=re.sub(r"^CHUYEN = .*$",'CHUYEN = {2: ("chui", 480, 720), 3: ("quet", 1), 4: ("doc", 1), 6: ("tron", 700, 700, "#FF3B5C"), 7: ("doc", 1), 9: ("tron", 480, 1240, "#FFC93C")}',s,count=1,flags=re.M)
i=s.index("full = lambda"); s=s[:i]+f"K = {K!r}; TEM = ('ĐÈN LED XOAY', 'den', '#C2188A')\n"+open("chung3.py",encoding="utf-8").read()+s[i:]
s=re.sub(r"(SC_LEN|SCRIPT|SENT)\[(\d+)\]",r"\1[K.get(\2, 0)]",s); s=re.sub(r"luc\((\d+), (\"[^\"]+\"|\d+), (0|9)\)",r"luc(\1, \2, K.get(\3, 0))",s)
doi('dan(c, dong_nho("Quảng cáo · Ảnh thật của shop", 28), 540, 224); ','')
i=s.index("        q = ra((t - cu) / .3); z = 1 + 1.05 * q"); j=s.index("    m = May(c, kf(t, (0, 1.12), (.35, 1.0), (g, 1.0)"); s=s[:i]+"        M0(c, 0.0); loe_trang(c, .8 * (1 - (t - cu) / .2)); return\n"+s[j:]
doi("cu = e - .42","cu = e - .2")
s=s.replace("CANH = [S0, S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11]",CODE.strip("\n")+"\nCANH = ["+", ".join(f"S{k}" if isinstance(k,int) else k for k,_ in S)+"]")
open("32c/canh.py","w",encoding="utf-8").write(s)
t=open(S_+"/tieng.py",encoding="utf-8").read(); t=re.sub(r"^_x = .*\nLANG = .*$","LANG = [(luc(0, 'đi', 0), luc(0, 'biến', 0) - .12)]",t,flags=re.M).rstrip()+"""
def _co(i, j, m): m = m[0] if isinstance(m, tuple) else m; return j < len(SCRIPT[i]) and (not isinstance(m, str) or m == "cuoi" or any(_s(w) == _s(m) for w in SCRIPT[i][j][1].split()))
TIENG = [(K[i], *q) for i, *q in TIENG if i in K and _co(K[i], q[0], q[1])] + [(0, 0, 0.0, "coi", .9), (0, 0, .05, "giat_minh", 1.0), (0, 0, "trần", "de", .7), (0, 0, "đi", "tach", 1.0), (0, 0, ("đi", .1), "xuoc_dia", .8), (0, 0, "Coi", "bop", .7, -.4), (0, 0, "phòng", "bop", .7), (0, 0, "trọ", "bop2", .7, .4), (0, 0, ("biến", -.08), "no_tram", 1.0), (0, 0, "biến", "bung_tay2", 1.0), (0, 0, "thành", "dam_dong_o", 1.0), (0, 0, "gì", "chum_choe", .8),
  (1, 0, 0.0, "bich_nang", .9), (1, 0, .06, "chum_choe", .9), (1, 0, "xoay", "chuong_gio", .8), (1, 0, "sáu", "lap_lanh", .9), (1, 0, "Vặn", "chit", .9), (1, 0, ("Vặn", .2), "chit", .8), (1, 0, "quẩy", "bung_tay", 1.0), (1, 0, ("quẩy", .2), "vo_tay", .9), (1, 0, ("cuoi", .3), "vut_cao", .8), (4, 0, .02, "bat_nay", .7), (4, 0, "chưa", "bop", .6), (5, 0, "đèn", "ben", .7)]
NHAC = {**{K[i]: v for i, v in NHAC.items() if i in K}, 0: "cang", 1: "vui"}; NEN_TIENG = {}
"""; open("32c/tieng.py","w",encoding="utf-8").write(t)
