"""Gối công thái học combo 2, bản 2 (1080x1920): "Sáng nay Sài Gòn bị nghiêng".
Khoe sai chỗ: Đời đổ thừa thành phố nghiêng. Cú lật: cổ thẳng rồi thì tới tiền nhà, Đời lại nghiêng."""
import os
GOI = os.environ.get("GOI_SKILL", "/mnt/project-files/skill-nguon"); VD = os.environ.get("THU_MUC_VIDEO", os.path.dirname(os.path.abspath(__file__)))
XUONG = os.environ.get("XUONG", "/mnt/project-files/characters/nhan-vat-moi/bo-dung/xuong_phim.py")
NGHI = {(0, 1): .1, (0, "cuoi"): .25, (2, 1): .12, (4, 1): .15, (4, "cuoi"): .1, (7, 1): .25, (7, "cuoi"): .75, (8, "cuoi"): .7}
AN_PHU_DE = {(0, 0)}
CHUYEN = {1: ("quet", 1), 3: ("chui", 400, 900), 6: ("quet", -1), 8: ("chui", 470, 900)}
exec(open(XUONG, encoding="utf-8").read())

# ---------- món hàng: ảnh thật của shop, cắt theo viền ----------
_V = [(17, 265), (22, 220), (45, 180), (85, 145), (140, 113), (215, 82), (300, 57), (390, 42), (480, 36), (575, 38), (650, 54), (720, 84), (800, 132), (880, 178), (960, 213), (1050, 244), (1150, 266), (1270, 290), (1370, 322), (1450, 362), (1510, 410), (1548, 460), (1572, 520), (1582, 600), (1578, 650), (1560, 690), (1500, 735), (1400, 787), (1300, 832), (1200, 876), (1100, 918), (1010, 940), (940, 940), (860, 925), (780, 905), (710, 872), (650, 825), (600, 775), (560, 725), (525, 675), (480, 635), (420, 597), (360, 568), (290, 545), (215, 520), (150, 480), (100, 440), (55, 385), (28, 330)]
def _cong(P, n=8):                                                # nối điểm bằng đường cong cho viền mượt
    o = []; N = len(P)
    for i in range(N):
        a, b, c, d = (np.array(P[(i + q) % N], float) for q in (-1, 0, 1, 2))
        for u in np.arange(0, 1, 1 / n): o.append(tuple(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)))
    return o
GW = 1000.0; _K = 3130 / GW
@lru_cache(None)
def goi_that():
    a = Image.open(f"{VD}/anh/goi4x.png").convert("RGB"); m = Image.new("L", a.size, 0); ImageDraw.Draw(m).polygon([(x * 2, y * 2) for x, y in _cong(_V)], fill=255); m = m.filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(2)); a = a.convert("RGBA"); a.putalpha(m)
    a = a.crop((34, 72, 3164, 1880)); p = 40; n = Image.new("RGBA", (a.width + 2 * p, a.height + 2 * p), (0, 0, 0, 0)); n.paste(a, (p, p)); q = n.getchannel("A").resize((n.width // 4, n.height // 4)).filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1.2)).resize(n.size, Image.BICUBIC).point(lambda v: min(255, max(0, (v - 90) * 4))); v = Image.new("RGBA", n.size, (255, 255, 255, 255)); v.putalpha(q); v.alpha_composite(n)
    return lam_lop(v, 1.25, 0, k=_K)
def goi(c, x, y, rong, rot=0.0, sx=1.0, sy=1.0, k=1.0): dan(c, goi_that(), x, y, rong / GW * k, rot, sx, sy)
def tren_goi(px, py, x, y, rong): return x + ((px - 1599) / _K) * rong / GW, y + ((py - 976) / _K) * rong / GW     # điểm trên goi4x -> chỗ trên hình
LOM, MEP = (1430, 540), (800, 800)
def om_goi(rong=290, dy=8, rot=0): return lambda c, x, y: goi(c, x, y + dy, rong, rot)

# ---------- đồ vật ----------
def giuong(c, y=1130, mau="#F7E3C8"):                              # giường nhìn ngang, mặt nệm ở y
    dan(c, _giuong(mau), 540, y - 60, neo=(.5, 0))
@lru_cache(None)
def _giuong(mau): return lop_svg(r_(20, 60, 1560, 170, mau, 46) + p_("M40 150 H1560", s="#E3C6A0", v=6) + "".join(p_(f"M{x} 176 q26 16 52 0", s="#E3C6A0", v=6) for x in range(90, 1500, 150)) + r_(0, 226, 1600, 92, "#C98B57", 22) + p_("M30 262 H1570", s="#A96F40", v=6) + r_(90, 316, 60, 130, "#A96F40", 10) + r_(1450, 316, 60, 130, "#A96F40", 10), 1600, 460, 1, .6)
def chan_men(c, x, y, t, mau="#F0525A", cao=250):                 # chăn phủ người nằm, thở nhẹ
    h = cao + 7 * math.sin(t * 2.2); o = f"M0 0 C-14 {-h*.55} 40 {-h*.98} 150 {-h} C330 {-h*1.1} 470 {-h*.8} 640 {-h*.72} C800 {-h*.66} 900 {-h*.6} 1010 {-h*.5} V0 Z"
    b = p_(o, mau) + p_(f"M150 {-h} C116 {-h*.7} 108 {-h*.3} 126 0", s="#C93A46", v=6) + p_(f"M340 {-h*.62} q60 34 130 12 M520 {-h*.36} q70 26 140 4", s="#C93A46", v=6)
    b += "".join(c_(px, -h * py, 17, "#FFC93C", 0) for px, py in ((250, .66), (420, .24), (560, .58), (680, .2), (230, .24))) + p_(f"M34 {-h*.62} C50 {-h*.9} 90 {-h*.97} 152 {-h*.985}", s="#FF9AA0", v=9); sv(c, b, x, y)
def goi_xep(c, x, y, h, w=390, mau="#FFFDF4", nhun=0.0):          # gối thường phồng xẹp theo h
    b = p_(f"M20 {-h*.45} Q-14 {-h-6} {w*.17} {-h} Q{w*.5} {-h*1.16-6} {w*.83} {-h} Q{w+14} {-h-6} {w-20} {-h*.45} Q{w+12} 2 {w*.83} 0 Q{w*.5} 6 {w*.17} 0 Q-12 2 20 {-h*.45} Z", mau) + "".join(p_(f"M{w*a} {-h*.82} q9 {h*.32} 0 {h*.64}", s="#DCC8A4", v=6) for a in (.24, .5, .76)); sv(c, b, x, y)
@lru_cache(None)
def jean(i): m, d = (("#5B82B8", "#40639A"), ("#7FA3D1", "#5B82B8"), ("#486CA5", "#2F4E80"))[i]; return lop_svg(r_(8, 46, 344, 46, d, 16) + r_(18, 8, 324, 46, m, 16) + p_("M36 69 H326 M44 31 H318", s=VANG, v=4, them='stroke-dasharray="13 9"') + r_(248, 16, 56, 32, "#C98B57", 5, 5), 360, 100)
def khan_cuon(c, x, y, r, dai=1.0): sv(c, r_(-92, -2 * r, 184, 2 * r, "#FFE3A0", r) + "".join(p_(f"M{q} {-2*r+5} V-5", s="#F08A3C", v=11) for q in (22, 48)) + c_(-92 + r * .5, -r, r * .52, "#FFD27A", VIEN, r) + c_(-92 + r * .5, -r, r * .22, "#FFF4D2", 5, r * .45), x, y)
@lru_cache(None)
def xe_may():
    o = p_("M300 300 L264 372", v=16) + "".join(c_(x, 330, 84, "#40393B") + c_(x, 330, 56, "#8E8A8C", 5) + c_(x, 330, 38, "#E3DCD0", 5) + c_(x, 330, 11, "#6F6A6C", 4) + p_(f"M{x-60} {292} a72 72 0 0 1 46 -34", s="#6B6265", v=8) for x in (150, 672)) + r_(6, 270, 176, 22, "#B9B3A8", 11, 6)
    o += p_("M50 216 Q66 130 204 132 L460 140 L522 276 L436 316 H288 Q246 232 150 228 Z", DO) + p_("M568 -8 L610 6 L688 248 Q698 304 646 308 L500 304 L488 268 L598 250 Z", DO) + p_("M136 178 H440", s=VANG, v=11) + p_("M84 200 Q104 154 200 152", s="#FF9AA0", v=9) + p_("M592 26 L650 210", s="#FF9AA0", v=9) + p_("M672 324 L610 80", v=20) + p_("M672 324 L610 80", s="#E3DCD0", v=8)
    return lop_svg(g_(o + p_("M586 -4 L530 -38 M596 -4 L646 -54", v=18) + c_(652, -62, 30, "#BFE3EA", 7) + c_(640, 50, 33, "#FFF1B5") + p_("M42 180 l-28 8 v34 l30 -6 Z", "#FFB74D", 6), "translate(10 110)"), 780, 540)
@lru_cache(None)
def giay_nha():
    k = 2; a = Image.new("RGBA", (520 * k, 640 * k), (0, 0, 0, 0)); d = ImageDraw.Draw(a); d.rounded_rectangle((0, 0, 520 * k - 1, 640 * k - 1), 26 * k, fill=_hex(MUC)); v = VIEN * k; d.rounded_rectangle((v, v, 520 * k - v, 640 * k - v), 20 * k, fill=_hex("#FFFDF4")); d.rounded_rectangle((v, v, 520 * k - v, 170 * k), 20 * k, fill=_hex(DO)); d.rectangle((v, 130 * k, 520 * k - v, 170 * k), fill=_hex(DO)); d.text((260 * k, 92 * k), "TIỀN NHÀ", font=pfont(104 * k), fill=(255, 255, 255, 255), anchor="mm")
    for i, (s, w) in enumerate((("Tiền phòng", 120), ("Điện, nước", 150), ("Giữ xe", 90))): y = (240 + i * 84) * k; d.text((46 * k, y), s, font=pfont(44 * k), fill=_hex(MUC), anchor="lm"); d.rounded_rectangle(((474 - w) * k, y - 9 * k, 474 * k, y + 9 * k), 9 * k, fill=_hex("#C9B79C"))
    o = Image.new("RGBA", (400 * k, 130 * k), (0, 0, 0, 0)); e = ImageDraw.Draw(o); e.rounded_rectangle((4 * k, 4 * k, 396 * k, 126 * k), 20 * k, outline=_hex(DO), width=9 * k); e.text((200 * k, 64 * k), "HÔM NAY!", font=pfont(74 * k), fill=_hex(DO), anchor="mm"); o = o.rotate(8, resample=Image.BICUBIC, expand=True); a.alpha_composite(o, (50 * k, 462 * k)); return lam_lop(a, 1.2, 0)
@lru_cache(None)
def buc(mau=NGOC, dam="#23857F", cao=110): return lop_svg(p_(f"M10 150 V{150+cao} A440 142 0 0 0 890 {150+cao} V150 Z", dam) + c_(450, 150, 440, mau, VIEN, 142) + f'<ellipse cx="450" cy="146" rx="380" ry="116" fill="#FFFFFF" opacity=".28"/>', 900, 300 + cao, 1, .7)
@lru_cache(None)
def sao4(): return lop_svg(p_("M40 2 Q45 35 78 40 Q45 45 40 78 Q35 45 2 40 Q35 35 40 2 Z", "#FFFFFF", 0), 80, 80, 0, 0)
def lap_lanh(c, t, cho): [dan(c, sao4(), x, y, s * max(0, math.sin(t * 3.4 + i * 1.7)) ** 2, t * 40) for i, (x, y, s) in enumerate(cho)]
@lru_cache(None)
def dau_tich(ok=True): return lop_svg(c_(50, 50, 44, XANH if ok else DO) + (p_("M28 52 L44 68 L74 34", s="#FFFFFF", v=12) if ok else p_("M34 34 L66 66 M66 34 L34 66", s="#FFFFFF", v=12)), 100, 100)
@lru_cache(None)
def dong_muc(s, co=52):                                          # một dòng trong bảng ba mục
    k = 2; f = pfont(co * k); w = int(f.getlength(s) + 130 * k); a = Image.new("RGBA", (w, 88 * k), (0, 0, 0, 0)); d = ImageDraw.Draw(a); d.rounded_rectangle((0, 0, w - 1, 88 * k - 1), 28 * k, fill=_hex(MUC)); d.rounded_rectangle((VIEN * k, VIEN * k, w - 1 - VIEN * k, 88 * k - 1 - VIEN * k), 22 * k, fill=_hex(KEM_)); d.text((98 * k, 44 * k), s, font=f, fill=_hex(MUC), anchor="lm"); return lam_lop(a, .8, 0)
def muc(c, t, t0, x, y, s, co=58):
    if t < t0: return
    L = dong_muc(s, co); k = ra((t - t0) / .28); dan(c, L, x - 260 * (1 - k), y, mo=k, neo=(44 / L.w, .5)); dan(c, dau_tich(), x + 46, y, .62 * nay((t - t0 - .12) / .25, 2.6))
@lru_cache(None)
def thuoc(h=520): return lop_svg(r_(5, 5, 84, h - 10, VANG, 14) + "".join(p_(f"M12 {y} H{50 if i % 5 == 0 else 34}", v=6) for i, y in enumerate(range(34, h - 20, 24))), 94, h)
@lru_cache(None)
def bong_thoai(s, mau="#FFFFFF", co=54):
    k = 2; f = pfont(co * k); L = s.split("|"); w = int(max(f.getlength(q) for q in L) + 80 * k); h = int((len(L) * co * 1.22 + 46) * k); a = Image.new("RGBA", (w, h + 46 * k), (0, 0, 0, 0)); d = ImageDraw.Draw(a); v = VIEN * k
    d.polygon([(70 * k, h - 20 * k), (150 * k, h - 20 * k), (56 * k, h + 44 * k)], fill=_hex(MUC)); d.rounded_rectangle((0, 0, w - 1, h - 1), 40 * k, fill=_hex(MUC)); d.rounded_rectangle((v, v, w - 1 - v, h - 1 - v), 34 * k, fill=_hex(mau)); d.polygon([(82 * k, h - 22 * k), (136 * k, h - 22 * k), (70 * k, h + 26 * k)], fill=_hex(mau))
    for i, q in enumerate(L): d.text((w / 2, (23 + co * 1.22 * (i + .5)) * k), q, font=f, fill=_hex(MUC), anchor="mm")
    return lam_lop(a, 1, 0)
@lru_cache(None)
def bien_kham(): a = lop_svg(r_(8, 8, 404, 190, "#FFFFFF", 26) + r_(32, 48, 110, 110, XANH, 20) + p_("M87 70 V136 M54 103 H120", s="#FFFFFF", v=20), 420, 206); return a
@lru_cache(None)
def nut_gio():
    k = 2; a = Image.new("RGBA", (640 * k, 148 * k), (0, 0, 0, 0)); d = ImageDraw.Draw(a); d.rounded_rectangle((0, 8 * k, 640 * k - 1, 148 * k - 1), 66 * k, fill=_hex(MUC)); d.rounded_rectangle((0, 0, 640 * k - 1, 138 * k), 66 * k, fill=_hex(MUC)); v = VIEN * k; d.rounded_rectangle((v, v, 640 * k - v, 138 * k - v), 60 * k, fill=_hex(DO)); d.text((378 * k, 68 * k), "GIỎ HÀNG", font=pfont(82 * k), fill=(255, 255, 255, 255), anchor="mm")
    P = [(62, 40), (88, 40), (104, 92), (158, 92), (172, 54), (94, 54)]; d.line([(x * k, y * k) for x, y in P], fill=(255, 255, 255, 255), width=11 * k, joint="curve"); [d.ellipse(((x - 9) * k, 101 * k, (x + 9) * k, 119 * k), fill=(255, 255, 255, 255)) for x in (112, 150)]; return lam_lop(a, 1.2, 0)
@lru_cache(None)
def la_mo(mau="#3E8E57"): return _mo(p_("M200 400 C40 330 -10 180 60 20 C190 60 300 190 200 400 Z", mau, 0) + p_("M200 400 C300 260 420 230 520 260 C480 380 340 440 200 400 Z", "#57A86B", 0), 540, 440, 15)
@lru_cache(None)
def _mo(b, w, h, r):                                              # tiền cảnh mờ
    import cairosvg
    a = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w+160}" height="{h+160}" viewBox="-80 -80 {w+160} {h+160}">{b}</svg>'.encode()))).convert("RGBA").filter(ImageFilter.GaussianBlur(r)); return Lop(_sk(a), a.width, a.height)
def rang_rac(c, x, y, k):                                         # mấy vạch nhói ở cổ
    sv(c, "".join(p_(f"M{math.cos(a)*62:.0f} {math.sin(a)*62:.0f} L{math.cos(a)*(100+30*k):.0f} {math.sin(a)*(100+30*k):.0f}", s=VANG, v=14) for a in (-.5, 0, .5)), x, y, k, bong=False)

# ---------- các cảnh ----------
def S0(c, t):      # mở màn: cả Sài Gòn nghiêng trong mắt Đời, rồi máy bật thẳng, lộ ra cái cổ vẹo
    s1 = luc(1, 0) - .06; v = luc(1, "Cái"); w = luc(1, "vẹo"); g = kf(t, (0, -13), (s1, -13.6, em), (s1 + .16, 2.4), (s1 + .34, 0)); lx, ly = lac(t, s1 + .02, .35, 14); l2 = lac(t, w, .4, 20)
    z = kf(t, (0, 1.05), (s1, 1.17, em), (s1 + .26, .84), (v, .87, em), (v + .2, 1.36), (9, 1.45, em)); mx = kf(t, (0, 712), (s1, 690, em), (s1 + .26, 540), (v, 540), (v + .2, 700)); my = kf(t, (0, 900), (s1 + .26, 900), (v, 900), (v + .2, 985)); m = May(c, z, mx, my, g, (lx + l2[0], ly + l2[1]))
    with m.lop(.5): c.save(); c.translate(540, 960); c.scale(1.22, 1.22); c.translate(-540, -960); ve_nen(c, "comtam", mo=9, dat=1500); c.restore()
    goc_co = kf(t, (0, 25), (s1, 25), (s1 + .12, 17), (s1 + .4, 26)) + 1.4 * math.sin(t * 5)
    with m.lop(1.0, rot=False):
        if t >= s1 - .01:
            hop = nay((t - s1) / .34, 1.3); nv(c, "G", 215, 1690 + 420 * (1 - hop), 1080, t, "om" if t < v else "chi_phai", ("om", v), cam=om_goi(400) if t < v else None, mat="cuoi" if t < v else "vui", than=-3)
        J = nv(c, "T", 700, 2015, 1500, t, "xoe" if t < s1 else "" if t < v else "gay_co", ("xoe", s1) if t < v else ("", v), mat="nghi" if .75 < t < s1 else "soc", dau=goc_co, than=3)
        if t > w: rang_rac(c, J["co"][0] + 120, J["co"][1] - 30, nay((t - w) / .2, 2.6))
    with m.lop(1.7, rot=False): dan(c, la_mo(), 1090 + 10 * math.sin(t), 1830, 1.25, 8)
    if t < s1: tia_toc(c, t, .5 * tat(t, 0, .5)); dan(c, chu_to("SÀI GÒN", VANG, 176), 500, 330, 1 + .12 * tat(t, 0, .3), g); dan(c, chu_to("BỊ NGHIÊNG?!", KEM_, 124), 530, 490, 1 + .2 * tat(t, .1, .3), g)
    dan_nhan(c, t, luc(1, "thẳng"), 470, 520, "THẲNG BĂNG!", mau=XANH, co=88, den=v); no_sao(c, t, w, 270, 1200, "RẮC!", r=165); toi_goc(c, .7)

def _dem(c, m, t, sang=74):                                       # phòng trọ ban đêm dùng chung
    with m.lop(.55): c.save(); c.translate(540, 1330); c.scale(1.2, 1.2); c.translate(-540, -1330); ve_nen(c, "phong", mo=8, dat=1330, nhat=.22); c.restore(); c.drawRect(skia.Rect.MakeLTRB(-600, -600, 1700, 2600), skia.Paint(Color=skia.Color(52, 70, 140, sang)))
@lru_cache(None)
def _than_quat(): return lop_svg(c_(130, 640, 104, "#4F86C6", VIEN, 26) + r_(116, 250, 28, 386, "#DCE3EA", 10) + r_(92, 470, 76, 56, "#4F86C6", 14) + c_(113, 498, 8, KEM_, 0) + c_(147, 498, 8, KEM_, 0), 260, 680)
def quat_may(c, x, y, t, k=1.0):                                  # quạt đứng, thứ phòng trọ nào cũng có
    dan(c, _than_quat(), x, y, k, neo=(.5, .98)); hy = y - 500 * k; lac_ = 12 * math.sin(t * .9)
    sv(c, c_(0, 0, 124, "#EAF2F6") + "".join(g_(p_("M0 0 C-46 -30 -52 -92 -10 -104 C28 -100 34 -44 0 0 Z", "#7FB4E3", 5), f"rotate({a + t * 1500 % 360:.0f})") for a in (0, 120, 240)) + "".join(p_(f"M{118 * math.cos(a):.0f} {118 * math.sin(a):.0f} L{30 * math.cos(a):.0f} {30 * math.sin(a):.0f}", s="#8FA5B5", v=4) for a in [i * math.pi / 8 for i in range(16)]) + c_(0, 0, 124, "none") + c_(0, 0, 28, "#4F86C6", 6), x + lac_ * .6, hy, k)
@lru_cache(None)
def dep(): return lop_svg(p_("M10 30 Q14 6 60 8 Q108 10 112 32 Q108 50 60 50 Q14 50 10 30 Z", "#4A5568") + p_("M44 10 Q70 34 98 14", s=DO, v=12), 122, 60)
@lru_cache(None)
def _lung_no():                                                   # Nợ nhìn từ sau lưng, dùng cho góc qua vai
    k = 3.0; m = skia.Surface(int(440 * k), int(760 * k)); q = m.getCanvas(); q.clear(0); q.scale(-k, k); q.translate(-470, -265); d = khop.XUONG["G"]["dat"]; khop.ve(q, "G", khop.tu_the(vaiL=18, vaiR=18), float(d[0]), float(d[1]), 1.0, bong=False)
    H, S_, V_ = "#3B3335", "#6A5A5C", "#201516"; tren = "M128 352 C104 410 100 500 146 588 "; day_ = "Q158 578 168 572 Q176 592 196 598 Q208 590 214 580 Q230 602 250 604 Q266 594 270 582 Q290 600 308 596 Q320 586 324 574 Q338 590 356 586 C396 520 404 420 368 345"
    b = p_("M186 624 C178 720 180 806 240 808 C300 806 306 710 292 624 Z", "#FBA6AE", 0) + p_(tren + day_ + " C330 296 180 292 128 352 Z", H, 0) + p_(tren + day_, s=V_, v=4) + p_("M247 312 C240 400 246 480 244 560", s=V_, v=3.4)
    b += p_("M222 330 C176 360 150 430 158 520 M204 352 C182 410 176 470 190 540 M270 330 C316 360 344 430 336 516 M290 352 C312 410 316 470 304 536", s=S_, v=5) + p_("M150 400 C142 430 140 460 144 490 M350 398 C360 430 360 460 356 486", s=S_, v=4)
    khop._dom(f'<svg xmlns="http://www.w3.org/2000/svg">{b}</svg>').render(q); a = Image.fromarray(m.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)); return lam_lop(a.filter(ImageFilter.GaussianBlur(4)), 1.3, 0, k=1.35)

def S1(c, t):      # rộng cả căn phòng trọ, rồi máy lao vô cái đầu: gối cao đầu gập, gối xẹp đầu rớt
    a = luc(0, "Cao"); b = luc(1, 0); r = luc(1, "rớt"); h = kf(t, (0, 92), (a, 92), (a + .22, 262, lambda x: nay(x, 2.4)), (b, 250, em), (b + .3, 34, vo)); u = kf(t, (0, 0), (a, 0), (a + .25, 27, lambda x: nay(x, 2)), (b, 25), (b + .12, 25), (r + .14, -17, lambda x: nay(x, 2)))
    l = lac(t, r + .08, .4, 24); m = May(c, kf(t, (0, .70), (a - .05, .735, em), (a + .22, 1.2), (b, 1.26, em), (b + .22, 1.05), (r + .1, 1.08), (r + .25, 1.3), (9, 1.36, em)), kf(t, (0, 540), (a - .05, 540), (a + .22, 470), (9, 440, em)), kf(t, (0, 1080), (a - .05, 1070, em), (a + .25, 930), (b, 930), (r + .25, 1010)), 0, l); _dem(c, m, t)
    with m.lop(.8): quat_may(c, -30, 1330, t, 1.0); nv(c, "G", 800, 1240, 800, t, "chi_trai", mat="vui" if t < a else "cuoi" if t < b else "nghi", than=-4, nx=-1.8, ny=1.4, quay=-.8)
    with m.lop(1):
        bong_san(c, 540, 1640, 800, 40); giuong(c, 1210); dan(c, dep(), 250, 1690, 1.1, -8); dan(c, dep(), 395, 1712, 1.1, 14); goi_xep(c, 120, 1212, h, 420); yc = 1212 - 104 - (h - 80) * .42; dau_nam(c, 560, yc, 1.28, u + 1.2 * math.sin(t * 3), "vui" if t < a else "met" if t < r else "soc", chop=.95 if t < a else 0, toc=10 * tat(t, r + .1, .6) * math.sin(t * 40)); chan_men(c, 520, 1216, t)
        if t < a:
            for i in range(3): w = (t * .9 + i / 3) % 1; dan(c, chu_to("z", KEM_, 90, 9), 330 + 60 * math.sin(w * 6) - 30 * i, 800 - 260 * w, (.55 + .5 * w) * _01(t / .2), -12, mo=1 - w)
    if a < t < b + .1: q = nay((t - a) / .25); mui_ten(c, 130, 900, 130, 900 - 230 * q, DO, 26) if q > .15 else None
    if t > r: q = nay((t - r) / .2); mui_ten(c, 105, 660, 105, 660 + 230 * q, DO, 26) if q > .1 else None
    dan_nhan(c, t, .12, 450, 500, "TẠI CÁI GỐI!", mau=TIM, co=80, den=a); dan_nhan(c, t, a, 470, 520, "GỐI CAO QUÁ", mau=DO, co=88, den=b); dan_nhan(c, t, b + .08, 470, 520, "GỐI XẸP LÉP", mau="#5C6BC0", co=88); no_sao(c, t, r + .1, 400, 740, "BỊCH!", mau=VANG, r=140); toi_goc(c)

def S2(c, t):      # kê ba cái quần jean, rồi Nợ chỉ mẹo cuốn khăn
    s1 = luc(1, 0) - .04; k1 = luc(1, "Cuốn") - .04; j0 = [luc(0, w) for w in ("ba", "quần", "cho")]
    if t < s1 or t >= k1:
        ke = t >= k1; tt = t - k1; m = May(c, kf(t, (0, .84), (j0[2], .9, em), (j0[2] + .2, 1.0), (s1, 1.03, em)) if not ke else kf(tt, (0, 1.42), (.5, 1.3), (3, 1.4, em)), 470 if ke else kf(t, (0, 600), (s1, 570, em)), 1030 if ke else kf(t, (0, 960), (s1, 870, em)), 0, lac(t, j0[2] + .16, .3, 14)); _dem(c, m, t)
        with m.lop(1):
            bong_san(c, 540, 1610, 660, 40); giuong(c, 1210); goi_xep(c, 120, 1212, 78 if not ke else 104, 420); n = 0
            if not ke:
                for i, a in enumerate(j0):
                    if t > a: y, q = rot_nay(t, a, -700, .2); dan(c, jean(i), 330 + (-14, 12, -6)[i], 1146 - i * 82 + min(0, y), sx=1 - q * .4, sy=1 + q, neo=(.5, .8), rot=(-3, 2, -4)[i]); n = i + em((t - a - .14) / .14)
                dau_nam(c, 560, 1090 - 74 * n, 1.22, -8 + 14 * n + 1.5 * math.sin(t * 4), "nghi" if t < j0[2] + .15 else "soc")
            else: r = 46 * nay((tt - .1) / .45, 1.6); khan_cuon(c, 548, 1212, max(4, r)); dau_nam(c, 560, 1086 - r * .3, 1.26, kf(tt, (0, -16), (.2, -16), (.6, 0, lambda x: nay(x, 2))), "vui" if tt > .45 else "met"); 
            chan_men(c, 520 if not ke else 610, 1216, t)
        if not ke:
            for i, a in enumerate(j0):
                if t > a + .15: dan(c, _sao(f"x{i+1}", VANG, 120 + 22 * i), 800, 760, nay((t - a - .15) / .2, 2.6) * (t < (j0 + [99])[i + 1] + .15), -8)
            with m.lop(1.5): dan(c, _lung_no(), 890 + 8 * math.sin(t * 1.3) + 40 * (1 - ra(t / .35)), 1556 - 26 * tat(t, j0[2] + .15, .4), .86, 3 + 2.5 * math.sin(t * 2.1) - 5 * em((t - j0[2] - .15) / .2), neo=(.5, .4))
            dan_nhan(c, t, .15, 500, 520, "QUẦN JEAN KÊ ĐẦU", mau="#486CA5", co=76)
        else:
            dan_nhan(c, t, k1 + .1, 480, 530, "CUỐN KHĂN LÓT CỔ", "MẸO KHỎI MUA", mau=XANH, co=78); q = em((tt - .6) / .3)
            if q > 0: c.drawLine(120, 960, 120 + 730 * q, 960, skia.Paint(AntiAlias=True, Color=skia.Color(47, 174, 102), StrokeWidth=12, StrokeCap=skia.Paint.kRound_Cap, PathEffect=skia.DashPathEffect.Make([34, 24], -t * 60)))
            dan(c, dau_tich(), 775, 800, 1.5 * nay((tt - .85) / .25, 2.6))
        toi_goc(c)
    else:
        u = t - s1; nen_mau(c, t, "#FFE7A8", "#FFB84D", 1, 540, 860); tia_toc(c, t, 1 - .5 * u, 540, 860); z = 1 + .24 * ra(u / .16) + .1 * u; m = May(c, z, 540, 850, 3 * tat(t, s1, .4), lac(t, s1, .3, 16))
        with m.lop(1): nv(c, "G", 545, 1830, 1540, t, "la_lang", mat="gian", dau=-5)
@lru_cache(None)
def _bang_mau(n): return tuple(_hex(n)[:3])
def goi_cat(c, lom, mep, t):                                      # cái gối cắt đôi nhìn ngang, chỉ để minh họa hình dáng
    d = f"M96 1186 C60 1120 70 {1010 - 20 * lom:.0f} 170 {1006 - 20 * lom:.0f} C262 {1002 - 14 * lom:.0f} 300 {1030 + 58 * lom:.0f} 400 {1030 + 58 * lom:.0f} C500 {1030 + 58 * lom:.0f} 560 {1016 - 40 * mep:.0f} 668 {1012 - 40 * mep:.0f} C782 {1016 - 34 * mep:.0f} 804 1110 776 1186 Q770 1204 740 1204 H132 Q104 1204 96 1186 Z"
    cham = "".join(c_(130 + 44 * i + 22 * (j % 2), 1180 - 30 * j, 6, "#C9C2D8", 0) for i in range(15) for j in range(3) if not (300 < 130 + 44 * i < 510 and j > 1)); sv(c, p_(d, "#5F6273", 50) + p_(d, "#5F6273", 36, "#5F6273") + p_(d, "#F1ECF7", 5) + cham)
def S3(c, t):      # lộ hàng góc từ dưới lên: bục trưng, tia xoay; máy lao xuyên vô chỗ lõm, thấy bên trong gối
    k = luc(0, "giữa"); x0 = luc(0, "lõm") + .02; n = luc(0, "đầu") - .04; e = luc(0, "mép"); d = luc(0, "đỡ"); X, Y, R = 500, 900, 900; px, py = tren_goi(*LOM, X, Y, R)
    if t < x0:
        v_ = vo((t - k) / (x0 - k)); m = May(c, kf(t, (0, 1.0), (k, 1.06, em)) * (1 + 4.2 * v_), 540 + (px - 540) * min(1, v_ * 5), 960 + (py - 960) * min(1, v_ * 5))
        with m.lop(.45): nen_mau(c, t, "#FFF3C9", "#7FD6CC", 1, 540, 900)
        with m.lop(1):
            c.save(); ngua_len(c, .2 * (1 - v_), 1500); y, q = rot_nay(t, .06, -1300, .3); dan(c, buc(cao=300), 500, 1235 + 500 * (1 - ra(t / .25)), 1.03); bong_san(c, 480, 1085, 400 * em((t - .15) / .2), 88 * em((t - .15) / .2), 1.1); goi(c, X, Y + 26 + min(0, y), R * 1.04, 1.2 * math.sin(t * 1.6), 1 - q * .5, 1 + q); lap_lanh(c, t, ((110, 640, 1.1), (850, 620, .8), (900, 860, 1.2), (190, 1130, .7), (640, 560, .9))); c.restore()
        giay_mau(c, t, .34, 500, 1050, 40); dan_nhan(c, t, .4, 480, 500, "GỐI CÔNG THÁI HỌC", "COMBO 2 CÁI", mau=DO, co=80, den=k + .06)
        if v_ > .35: tia_toc(c, t, v_, 540, 960)
    else:
        u = t - x0; m = May(c, kf(u, (0, 1.5), (.3, 1.0), (e - x0, 1.05, em), (e - x0 + .22, 1.2), (d + .1 - x0, 1.23, em), (d + .4 - x0, 1.04), (9, 1.08, em)), kf(t, (0, 480), (e, 470), (e + .22, 560), (d + .1, 560), (d + .4, 480)), kf(t, (0, 960), (e, 960), (e + .22, 980), (d + .4, 960)), 0, lac(t, n + .16, .3, 12))
        with m.lop(.45): nen_mau(c, t, "#FFF1DC", "#F9B98C", .8, 430, 900)
        with m.lop(1):
            lom = nay((u - .05) / .25, 1.8); mep = .35 + .65 * nay((t - e) / .28, 2.2); bong_san(c, 420, 1212, 380, 22); goi_cat(c, lom * .9 + .1, mep, t)
            f = (t - n) / .17; yh = 925 - 900 * (1 - _01(f) ** 2) - 22 * tat(t, n + .17, .3) + 8 * mep; g = kf(t, (0, -8), (e, -8), (e + .26, 0, lambda x: nay(x, 2)))
            if f > 0:
                yb = 1206 + (yh - 925) * (f < 1); sv(c, r_(560, -44, 260, 88, "#FBC9A0", 30) + p_("M600 30 H780", s="#EFAE80", v=9), 0, yh); dau_nam(c, 596, yh, 1.08, g, "nghi" if t < e + .1 else "vui", chop=.95 if t > d + .3 else 0, ny=1, nx=.8)
                sv(c, p_("M0 0 C-12 -170 20 -300 130 -312 C300 -320 420 -240 560 -220 V0 Z", NGOC) + p_("M96 -306 C70 -210 66 -100 80 0", s="#23857F", v=6) + "".join(c_(x, y, 16, KEM_, 0) for x, y in ((170, -210), (260, -110), (330, -230), (420, -130))), 756, yb)
        if u < e - x0: q = nay((u - .12) / .22); mui_ten(c, 395, 660, 395, 660 + 130 * q + 10 * math.sin(t * 9), NGOC, 24) if q > .2 and t < n else None
        if e <= t < d + .1: vong_song(c, t, e + .12, 690, 975, 130, VANG, 16, .5, 90)
        if t > e + .05 and t < d + .15: q = nay((t - e - .05) / .22); mui_ten(c, 680, 1385, 680, 1385 - 160 * q, "#F08A3C", 26) if q > .2 else None
        dan_nhan(c, t, x0 + .06, 480, 530, "GIỮA LÕM", "CHO ĐẦU NẰM", mau=NGOC, co=96, den=e); dan_nhan(c, t, e + .06, 480, 530, "MÉP NHÔ", "ĐỠ DƯỚI CỔ", mau="#F08A3C", co=96); dan(c, dau_tich(), 800, 740, 1.4 * nay((t - d - .22) / .25, 2.6)); dan(c, dong_nho("Hình minh họa, cắt ngang cái gối", 28), 440, 1432, em(u / .2)); loe_trang(c, .8 - u / .14); toi_goc(c, .5)

def S4(c, t):      # hẻm: gối rớt xuống làm yên xe, Đời phóng đi, Nợ la
    y0 = luc(0, "yên"); s1 = luc(1, 0) - .04; di = kf(t, (0, 0), (s1 - .1, 0), (s1 + .1, -50), (s1 + 1.15, 1300, vo)); z = kf(t, (0, 1.0), (y0, 1.04, em), (y0 + .22, 1.07), (s1, 1.1, em), (s1 + .22, .98), (9, 1.02, em)); m = May(c, z, kf(t, (0, 540), (y0 + .2, 490), (s1, 490), (s1 + .2, 540)), kf(t, (0, 930), (y0 + .2, 868), (s1 + .2, 930)), 0, lac(t, y0 + .1, .3, 16))
    thap = t < s1 - .02; day_ = 1640
    with m.lop(.55):
        if thap: ngua_len(c, .30, day_); c.translate(540, day_); c.scale(1.24, 1.24); c.translate(-540, -day_)
        ve_nen(c, "hem", mo=8, dat=1450, tx=-.12 * di)
    with m.lop(1):
        if thap: ngua_len(c, .34, day_); c.translate(540, day_); c.scale(1.2, 1.2); c.translate(-530, -day_ + 60)
        rung = 3 * math.sin(t * 55) * (t > s1 - .2); c.save(); c.translate(di, 0); c.rotate(-7 * em((t - s1) / .25) * (t < s1 + .9), 200, 1400) if hasattr(c, "x") else None
        bong_san(c, 480, 1452, 420, 34); rx = 470; yg, q = rot_nay(t, y0 - .1, -900, .22); vui = t > y0 + .1; nv(c, "T", rx - 80, 1500 + rung - 30 * tat(t, y0 + .12, .3), 1020, t, "xoe" if not vui else "len_phai" if t < s1 else "tay_hong", ("xoe", y0 + .12), mat="goc" if not vui else "vui" if t < y0 + .45 else "cuoi", bong=False, nx=-1.2, ny=1.8, gat=.5 if y0 + .1 < t < y0 + .45 else 0, dau=4 * math.sin(t * 6), toc=(-14 if t > s1 else 0), noi=None); dan(c, xe_may(), 480, 1240 + rung, 1.04)
        if t > y0 - .1: goi(c, 335, 1090 + rung + min(0, yg), 430, -6, 1 - q * .4, 1 + q)
        c.restore()
        if t > s1 + .2:
            for i in range(7): u = (t * 1.6 + i / 7) % 1; c.drawCircle(60 + di - 60 - 170 * u, 1400 - 70 * u - 12 * (i % 3), 18 + 62 * u, skia.Paint(AntiAlias=True, Color=skia.Color(255, 250, 240, int(190 * (1 - u)))))
    if t >= s1 - .02: h = nay((t - s1) / .28, 1.4); mm = May(c, 1 + .05 * (t - s1), 760, 1000); _ = mm.lop(1).__enter__(); nv(c, "G", 335 - 520 * (1 - h), 1990, 1330, t, "chi_phai" if t > s1 + .42 else "xoe", ("xoe", s1 + .42), mat="gian", than=5, bong=False); c.restore()
    dan_nhan(c, t, y0 + .12, 480, 520, "YÊN XE ÊM NHẤT HẺM", mau=VANG, chu=MUC, co=72, den=s1); dan_nhan(c, t, luc(1, "ngủ"), 400, 520, "GỐI ĐỂ NGỦ!", mau=DO, co=100)
    no_sao(c, t, y0 + .1, 128, 850, "PHỊCH!", r=108, mau=NGOC, den=s1); toi_goc(c, .7)

def S5(c, t):      # góc nhìn thứ nhất, từ trên xuống: đặt gối, đặt đầu, canh ngang lưng
    a = luc(0, 0) + .1; b = luc(0, "mép"); d = luc(0, "đầu", ) if False else luc(0, "ngang"); X, Y, R = 500, 1070, 830; px, py = tren_goi(*LOM, X, Y, R); m = May(c, kf(t, (0, 1.12), (.3, 1.0), (b, 1.04, em), (b + .22, 1.22), (d - .15, 1.25, em), (d + .1, 1.0), (9, 1.04, em)), kf(t, (0, 540), (b, 540), (b + .22, 440), (d - .15, 440), (d + .1, 540)), kf(t, (0, 960), (b, 960), (b + .22, 1040), (d - .15, 1040), (d + .1, 960)), 0)
    with m.lop(.8): _ga_giuong(c)
    with m.lop(1):
        y, q = rot_nay(t, -.12, -500, .2); bong_san(c, X, Y + 170, 400, 90, .7); goi(c, X, Y + min(0, y), R, 0, 1 - q * .3, 1 + q * .7)
        k = em((t - a) / .22); hx, hy = px + 6, py + 10 - 760 * (1 - k) - 16 * tat(t, a + .2, .3); G = 38 + 10 * (1 - k)
        c.save(); c.translate(hx, hy); c.rotate(G); c.translate(0, 165)                        # gốc tại chân cổ
        nv(c, "T", 0, 510, 850, t, "tay_hong", mat="vui" if t > b else "nghi", chop=.96 if t > d + .1 else 0, bong=False, noi=0, than=0, dau=kf(t, (0, -12), (b, -12), (b + .25, 0, lambda x: nay(x, 2)))); c.restore()
        c.save(); c.translate(hx, hy); c.rotate(G); sv(c, p_("M-330 60 C-200 10 -90 26 0 34 C100 26 210 10 330 60 C364 74 376 92 380 126 L420 1300 H-420 L-380 126 C-376 92 -364 74 -330 60 Z", NGOC) + p_("M-300 110 C-180 62 -90 76 0 82 C100 76 190 62 306 110", s="#23857F", v=7) + "".join(c_(x, y, 22, KEM_, 0) for x, y in ((-200, 220), (0, 190), (200, 230), (-90, 340), (110, 350), (-250, 420), (260, 450), (0, 500))), 0, 270); c.restore()
        if t > d:
            u = em((t - d) / .3); g = math.radians(G + 90); x0, y0 = hx - 210 * math.cos(g) + 195 * math.sin(g), hy - 210 * math.sin(g) - 195 * math.cos(g); L = 850 * u; q = skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255), StrokeWidth=26, StrokeCap=skia.Paint.kRound_Cap); c.drawLine(x0, y0, x0 + L * math.cos(g), y0 + L * math.sin(g), q); q.setColor(skia.Color(47, 174, 102)); q.setStrokeWidth(14); c.drawLine(x0, y0, x0 + L * math.cos(g), y0 + L * math.sin(g), q)
        else: vong_song(c, t, b + .15, hx - 80, hy + 120, 150, VANG, 14, .6); vong_song(c, t, a + .2, px, py, 230, VANG, 14, .5)
    v = 150 * em((t - .28) / .25) + 520 * em((t - d + .1) / .25)
    for lat in (1, -1): tay_minh(c, 540 + lat * (380 - 50 * em((t - b) / .2) * (t < d)), 1330 + v - 20 * abs(math.sin(t * 8)) * (b < t < d), 2.3, -lat * 14, "nam" if t < .3 else "xoe")
    muc(c, t, a, 110, 480, "Đầu vô chỗ lõm"); muc(c, t, b, 110, 584, "Mép sát dưới cổ"); muc(c, t, d, 110, 688, "Đầu ngang lưng"); toi_goc(c, .5)
@lru_cache(None)
def _ga_nen():
    import cairosvg
    b = r_(0, 0, 1500, 2300, "#FBE6CF", 0, 0) + "".join(c_(40 + 150 * i + 75 * (j % 2), 40 + 130 * j, 20, "#F6CFAF", 0) for i in range(10) for j in range(18)) + "".join(p_(f"M{x} {y} q160 {k} 330 -10", s="#EDC9A4", v=12) for x, y, k in ((100, 380, 60), (900, 620, -50), (200, 1500, 50), (1000, 1500, 60), (760, 260, 40)))
    return _sk(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="2300">{b}</svg>'.encode()))).convert("RGB").filter(ImageFilter.GaussianBlur(3)))
def _ga_giuong(c): c.drawImageRect(_ga_nen(), skia.Rect.MakeXYWH(-210, -190, 1500, 2300), LAY_, skia.Paint())

def ban_ca_phe(c): dan(c, _ban(), 540, 1360, neo=(.5, 0))
@lru_cache(None)
def _ban(): return lop_svg(r_(-40, 30, 1240, 700, "#A5683C", 0) + r_(-40, 10, 1240, 90, "#D9975E", 30) + p_("M60 44 H700 M780 44 H1080", s="#EDB784", v=8) + p_("M120 180 H560 M700 260 H1040 M200 380 H820", s="#8C5530", v=8), 1160, 640)
def S6(c, t):      # quán cà phê: Nợ nói thẳng với người coi
    h = luc(0, "chiều"); k = luc(0, "Mỏi"); m = May(c, kf(t, (0, 1.0), (k, 1.06, em), (k + .24, 1.14), (9, 1.19, em)), kf(t, (0, 540), (k, 520, em), (k + .24, 480)), kf(t, (0, 960), (k + .24, 920)))
    with m.lop(.5): ve_nen(c, "caphe", mo=10, dat=1500)
    with m.lop(1): nv(c, "G", 350, 1960, 1470, t, "chi_trai" if False else "xoe_phai" if t < k else "chi", ("xoe_phai", k), mat=("vui" if h - .25 < t else "goc") if t < k else "nghi", dau=-3 + 6 * em((t - h + .25) / .2) * (t < k), nx=1.5 * em((t - h + .25) / .15) if t < k else 0, ny=1.1 * em((t - h + .25) / .15) if t < k else 0, quay=.9 * em((t - h + .25) / .2) if t < k else 0, **(dict(vaiR=86, khuyuR=116, tayR="chi") if t >= k else {}))
    with m.lop(1.7): dan(c, la_mo(), 60 + 9 * math.sin(t), 1760, 1.2, -30, sx=-1)
    if t < k: L = bong_thoai("Shop ơi, gối cao|bao nhiêu phân?"); ban_ca_phe(c); dan(c, L, 600, 545, nay((t - .15) / .3), -2, neo=(.3, .5)); q = nay((t - h) / .3); bong_san(c, 620, 1400, 200, 24); goi(c, 620, 1300, 430, 0, k=nay((t - .1) / .3)); dan(c, thuoc(300), 862, 1420, q, 0, neo=(.5, 1))
    else: ban_ca_phe(c); q = nay((t - k) / .3); dan(c, bien_kham(), 650, 1290, q * 1.1); dan(c, dong_chu("ĐI KHÁM", 60), 724, 1292, q); dan_nhan(c, t, k + .1, 480, 530, "MỎI HOÀI KHÔNG BỚT?", mau="#F08A3C", co=74)
    dong = dong_nho("Gối để kê đỡ cổ, mỏi lâu thì hỏi bác sĩ"); dan(c, dong, 480, 1435, em((t - k) / .2)); toi_goc(c, .6)
@lru_cache(None)
def dong_chu(s, co): k = 2; f = pfont(co * k); a = Image.new("RGBA", (int(f.getlength(s) + 20), int(co * 1.4 * k)), (0, 0, 0, 0)); ImageDraw.Draw(a).text((a.width / 2, a.height / 2), s, font=f, fill=_hex(MUC), anchor="mm"); return lam_lop(a, 0, 0)

def S7(c, t):      # cổ thẳng rồi, tới tiền nhà, Sài Gòn lại nghiêng
    d = luc(0, "đóng") - .05; s1 = luc(1, 0) - .02; n = luc(1, "Sài"); g = kf(t, (0, 0), (n, 0), (n + .3, -14, lambda x: nay(x, 1.8)), (9, -15, em)); z = kf(t, (0, 1.0), (d, 1.04, em), (s1, 1.06, em), (s1 + .18, 1.3), (n, 1.32, em), (n + .3, 1.12), (9, 1.2, em)); m = May(c, z, kf(t, (0, 540), (s1, 540), (s1 + .18, 400), (n + .3, 450)), kf(t, (0, 960), (s1 + .18, 880), (n + .3, 930)), g, lac(t, d + .12, .35, 22))
    with m.lop(.5): c.save(); c.translate(540, 960); c.scale(1.24, 1.24); c.translate(-540, -960); ve_nen(c, "phong", mo=9, dat=1500); c.restore()
    with m.lop(1, rot=False):
        nv(c, "G", 850, 1640, 1050, t, "xoe_trai" if t < d else "chi_trai", ("xoe_trai", d), mat="vui" if t < s1 else "cuoi", than=-3)
        J = nv(c, "T", 385, 2010, 1500, t, "tay_hong" if t < d else "xoe" if t < n else "gay_co", ("tay_hong" if t < n else "xoe", d if t < n else n), mat="cuoi" if t < d else "soc" if t < n else "buon", dau=kf(t, (0, 0), (n, 0), (n + .25, 27, lambda x: nay(x, 2.2))), than=kf(t, (0, 0), (n, 0), (n + .3, 5)))
        if t < d: sv(c, p_(f"M0 0 V{-215*em(t/.3):.0f}", s="#FFFFFF", v=26) + p_(f"M0 0 V{-215*em(t/.3):.0f}", s=XANH, v=14), J["co"][0], J["co"][1] + 260, bong=False); dan(c, dau_tich(), J["co"][0] + 190, J["co"][1] - 10, 1.3 * nay((t - .3) / .25, 2.4))
        if t > n + .1: rang_rac(c, J["co"][0] + 130, J["co"][1] - 20, nay((t - n - .1) / .2, 2.6))
    if d <= t < s1 + .3: u = (t - d) / .2; k = .25 + .95 * nay(u, 1.8); q = em((t - s1) / .28); w = nay((t - luc(0, "đi")) / .3, 1.2); dan(c, giay_nha(), 520 - 190 * w + 900 * q, 900 + 450 * w - 500 * q, k * (1.12 - .5 * w), -6 + 5 * tat(t, d + .1, .5) * math.sin(t * 34) + 60 * q)
    if t > n + .15: mo_hoi(c, t, J["dau"])
    if t > n + .1: dan(c, chu_to("NGHIÊNG NỮA!", VANG, 116), 480, 545, nay((t - n - .1) / .25, 2.2), -10)
    toi_goc(c, .7)
def mo_hoi(c, t, D): [sv(c, p_("M0 -26 C16 -4 20 6 20 14 A20 20 0 0 1 -20 14 C-20 6 -16 -4 0 -26 Z", "#7FD3F0", 5), D[0] + s * (250 + 60 * u), D[1] - 200 + 150 * u * u - 60 * u, 1.1 * (1 - u * u), s * 25, bong=False) for s, l in ((1, 0), (-1, .5)) for u in [(t * 1.4 + l) % 1]]

def S8(c, t):      # bờ sông: hai cái gối, nút giỏ hàng, hai đứa thò đầu ra sau
    h = luc(0, "Combo"); g = luc(0, "giỏ"); m = May(c, kf(t, (0, 1.05), (h, 1.1, em), (h + .24, .98), (9, 1.05, em)), 540, 960)
    with m.lop(.5): ve_nen(c, "bensong", mo=9, dat=1420)
    with m.lop(1):
        k = em((t - h) / .25); y = 1690 - 40 * k; nv(c, "T", 285, y, 1180, t, "len_troi" if t > h else "xoe_phai", ("xoe_phai", h), dt="nhun", mat="cuoi", dau=16 if t < h else 0, bong=False); nv(c, "G", 700, y + 10, 1140, t, "len_troi" if t > h else "chi_trai", ("chi_trai", h), dt="nhun", mat="goc" if t < h else "cuoi", bong=False)
        dan(c, buc(VANG, "#D99A1E", 460), 480, 1040, 1.12, neo=(.5, 0))
        for i, (x, yy, w, r) in enumerate(((300, 1175, 560, -4), (655, 1205, 590, 4))): q = nay((t - h + .05 - .14 * i) / .3, 1.8) if i else 1; goi(c, x + (170 * (1 - k) if not i else 0), yy + 130 * (1 - k) * 0 + 8 * math.sin(t * 3 + i), w, r, k=max(q, 0))
        lap_lanh(c, t, ((90, 1080, 1), (880, 1090, 1.1), (470, 1080, .9)))
    giay_mau(c, t, h + .1, 480, 1150, 56, 1.1)
    if t < h: dan_nhan(c, t, .2, 480, 530, "SÀI GÒN NGHIÊNG", "GỬI ĐỨA NÀO SÁNG DẬY THẤY", mau=DO, co=88, den=h)
    dan_nhan(c, t, h + .05, 480, 520, "COMBO 2 GỐI", mau=VANG, chu=MUC, co=104)
    if t > g - .2: q = nay((t - g + .2) / .3, 1.8); nhip = max(0, math.sin((t - g) * 7)); dan(c, nut_gio(), 470, 1398, q * (1 - .06 * nhip)); tay_chi(c, 735, 1425 + 26 * (1 - nhip), q)
    dan(c, dong_nho("Quảng cáo · Ảnh thật của shop", 28), 540, 224, em(t / .2)) if t > .2 else None; toi_goc(c, .6)
@lru_cache(None)
def _tay_chi(): return lop_svg(p_("M60 8 C78 8 84 20 84 36 V98 C96 90 110 94 114 106 C126 100 138 106 140 118 C152 114 162 122 162 138 V178 C162 214 140 236 108 236 C78 236 64 222 50 200 L16 152 C8 138 24 122 38 134 L38 36 C38 20 44 8 60 8 Z", "#FFE1C4"), 170, 244)
def tay_chi(c, x, y, k): dan(c, _tay_chi(), x, y, .8 * k, -18, neo=(.35, .1))
CANH = [S0, S1, S2, S3, S4, S5, S6, S7, S8]
# (cảnh, câu, mốc, tên tiếng, độ to, lệch trái phải -1..1). Tên có dấu ~ là tiếng máy tạo trong kho cũ, còn lại là tiếng thu thật trong tieng-that/.
TIENG = [(0, 0, 0, "hit_ha", .9), (0, 0, 0, "vut_hoat_hinh", .6), (0, 0, "nghiêng", "bat_nay", .9), (0, 1, (0, -.42), "xuoc_dia", 1.0), (0, 1, (0, -.06), "vut", .8), (0, 1, "thẳng", "bop", .9, -.3), (0, 1, ("băng", .15), "len_not", .6), (0, 1, "Cái", "vut_ngan", .9), (0, 1, "vẹo", "rac", 1.25), (0, 1, "vẹo", "no_tram", .7), (0, 1, ("cuoi", .02), "chit", .7, .3),
         (1, 0, (0, -.14), "vut", .9), (1, 0, .12, "bop2", .8, -.3), (1, 0, ("gối", .3), "ngay", .8, -.4), (1, 0, ("Cao", -.04), "vut_ngan", .9), (1, 0, "Cao", "~huyt_len", .6), (1, 0, ("Cao", .22), "bong_no", .7, -.3), (1, 0, "gập", "gion", 1.0), (1, 1, 0, "~bum", .8), (1, 1, .08, "bop2", .8), (1, 1, ("rớt", -.05), "~huyt_xuong", .6), (1, 1, ("rớt", .1), "nem", 1.1), (1, 1, ("rớt", .11), "bich", 1.0),
         (2, 0, (0, -.08), "vai", .9), (2, 0, .15, "bop2", .7), (2, 0, ("ba", .18), "vai2", .9, -.3), (2, 0, ("ba", .19), "nem", .7, -.3), (2, 0, ("ba", .32), "bop2", .7, .3), (2, 0, ("quần", .18), "vai", .9, -.3), (2, 0, ("quần", .19), "bich", .8, -.3), (2, 0, ("quần", .32), "bop2", .8, .3), (2, 0, ("cho", .18), "bich_nang", 1.0, -.2), (2, 0, ("cho", .30), "chit", .8, -.2), (2, 0, ("cho", .34), "bop", .9, .3),
         (2, 1, (0, -.10), "giat_minh", 1.0), (2, 1, 0, "no_tram", .8), (2, 1, .42, "vit", .9), (2, 1, ("Cuốn", -.05), "vut_ngan", .9), (2, 1, ("Cuốn", .12), "vai2", .9), (2, 1, ("Cuốn", .56), "phet", .8), (2, 1, ("Cuốn", .82), "len_not", .7),
         (3, 0, (0, -.12), "vut", .9), (3, 0, .12, "vut_cao", .8), (3, 0, .34, "nem", 1.1), (3, 0, .38, "lap_lanh", .8), (3, 0, .42, "bop", .8), (3, 0, "giữa", "vut", 1.0), (3, 0, ("lõm", .02), "bong_no", .8), (3, 0, ("lõm", .1), "bop2", .7), (3, 0, ("đầu", .13), "nem", 1.0), (3, 0, "mép", "chit", .7), (3, 0, ("mép", .06), "bop", .8), (3, 0, ("đỡ", .24), "dung_roi", .8),
         (4, 0, .02, "chuong_xe", .7, .4), (4, 0, ("yên", -.16), "vut_cao", .8), (4, 0, ("yên", .1), "nem", 1.1, -.2), (4, 0, ("yên", .14), "bop", .8), (4, 0, ("máy", .1), "coi", .8, .3), (4, 1, (0, -.34), "no_may", .8), (4, 1, 0, "vut_ngan", .8, -.4), (4, 1, .28, "rong_ga", 1.1, .3), (4, 1, .5, "vut_hoat_hinh", .7, .5), (4, 1, "ngủ", "bop", .9, -.2), (4, 1, ("cuoi", -.02), "cuoi_khuc_khich", .7, .7),
         (5, 0, .05, "nem", 1.0), (5, 0, .14, "chup", .9, -.4), (5, 0, .30, "bich", .7), (5, 0, "mép", "chup", .9, -.4), (5, 0, ("mép", .1), "vai", .6), (5, 0, "ngang", "chup", .9, -.4), (5, 0, ("ngang", .06), "phet", .9), (5, 0, ("ngang", .3), "dung_roi", .7), (5, 0, ("cuoi", -.05), "tho_dai", .7),
         (6, 0, (0, -.1), "vut2", .9), (6, 0, .15, "bong_bong", .9, .2), (6, 0, .22, "tach", .7, .3), (6, 0, "chiều", "bung_tay", .8, .5), (6, 0, ("cao", .3), "ly", .6, .5), (6, 0, ("Mỏi", .05), "bop", .8), (6, 0, ("Mỏi", .1), "vut_ngan", .7), (6, 0, ("đi", .02), "chuong_ban", .8, .3),
         (7, 0, (0, -.03), "bung_tay2", .7), (7, 0, .3, "len_not", .8), (7, 0, ("đóng", -.05), "vut_ngan", 1.0), (7, 0, ("đóng", .06), "tat_giay", 1.2), (7, 0, ("đóng", .08), "no_tram", .7), (7, 0, ("đóng", .2), "tien", .8), (7, 0, "đi", "giay", .8, -.3), (7, 0, ("cuoi", .03), "hit_ha", 1.0), (7, 1, 0, "vut2", .8, .5), (7, 1, "Sài", "bat_nay", .9), (7, 1, ("Sài", .2), "rac", 1.0), (7, 1, ("cuoi", -.02), "ken_buon", 1.0),
         (8, 0, (0, -.12), "vut", .9), (8, 0, .2, "bop2", .8), (8, 0, "nghiêng", "bat_nay", .6), (8, 0, ("Combo", -.38), "trong_don", .5), (8, 0, "Combo", "chum_choe", .8), (8, 0, ("Combo", .08), "bong_no", .9), (8, 0, ("Combo", .1), "vo_tay", .8), (8, 0, ("Combo", .2), "nem", .8, .2), (8, 0, ("giỏ", -.15), "bop", .8), (8, 0, "giỏ", "tien", 1.0), (8, 0, ("nha", .15), "chup", .8, .3), (8, 0, ("cuoi", .12), "cuoi_be", .7)]
NEN_TIENG = {0: ("nen_pho", .5), 1: ("nen_de", .5), 2: ("nen_de", .4), 4: ("nen_pho", .7), 6: ("nen_quan", .35), 7: ("nen_de", .3), 8: ("nen_pho", .4)}
NHAC = {0: "bua", 1: "vui", 3: "vui", 4: "bua", 5: "vui", 7: "bua", 8: "vui"}
if __name__ == "__main__":
    if sys.argv[1] == "gio": ghi_gio(TIENG, NHAC, [(moc(2, 1, 0) - .05, moc(2, 1, 0) + .4), (moc(7, 0, "cuoi"), moc(7, 1, 0) + .3)]); print(TOTAL)
    else: chay()
