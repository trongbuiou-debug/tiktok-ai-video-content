"""Đồ vật và khung cảnh dùng chung cho Nợ và Đời. canh.py exec file này ngay sau xuong_phim.py."""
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

@lru_cache(None)
def _tay_chi(): return lop_svg(p_("M60 8 C78 8 84 20 84 36 V98 C96 90 110 94 114 106 C126 100 138 106 140 118 C152 114 162 122 162 138 V178 C162 214 140 236 108 236 C78 236 64 222 50 200 L16 152 C8 138 24 122 38 134 L38 36 C38 20 44 8 60 8 Z", "#FFE1C4"), 170, 244)
def tay_chi(c, x, y, k): dan(c, _tay_chi(), x, y, .8 * k, -18, neo=(.35, .1))

# ---------- món hàng: ảnh thật đã tách nền, có viền trắng ----------
@lru_cache(None)
def anh_that(ten, rong=1000.0):
    a = Image.open(f"{VD}/anh/{ten}.png").convert("RGBA"); return lam_lop(a, 1.25, 0, k=a.width / rong)
def hang(c, ten, x, y, rong, rot=0.0, k=1.0, sx=1.0, sy=1.0, neo=(.5, .5), mo=1.0): dan(c, anh_that(ten), x, y, rong / 1000 * k, rot, sx, sy, mo, neo)
def cam_hang(ten, rong, dx=0, dy=0, rot=0): return lambda c, x, y: hang(c, ten, x + dx, y + dy, rong, rot)
# ---------- khung cảnh ----------
def nen(c, m, k, dat=1450, mo=8, sau=.5, z=1.22, toi=0, **kw):       # hậu cảnh mờ; toi: phủ xanh đêm 0..200
    with m.lop(sau):
        c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-540, -960); ve_nen(c, k, mo=mo, dat=dat, **kw); c.restore()
        if toi: c.drawRect(skia.Rect.MakeLTRB(-900, -900, 2000, 2900), skia.Paint(Color=skia.Color(38, 48, 110, toi)))
def ban_go(c, y, mau="#D79B62", dam="#A96F40"):                    # mặt bàn cắt ngang mép dưới
    sv(c, r_(-400, y, 1880, 900, mau, 0) + r_(-400, y, 1880, 46, "#EBB77F", 0, 0) + p_(f"M-400 {y+46} H1480", s=dam, v=6) + p_(f"M-400 {y} H1480"), bong=False)
def canh_buc(c, t, ve, k0=9e9, nen_="#FFF3C9", dam="#7FD6CC", buc_=None, y=1235, chop_=True):    # lộ hàng: bục rơi vô, hàng rớt xuống nảy, pháo giấy
    m = May(c, kf(t, (0, 1.0), (k0, 1.07, em)) if k0 < 9e8 else 1 + .02 * t)
    with m.lop(.45): nen_mau(c, t, nen_, dam, 1, 540, 900)
    with m.lop(1):
        c.save(); ngua_len(c, .16, 1500); dan(c, buc_ or buc(cao=300), 500, y + 500 * (1 - ra(t / .25)), 1.03); y_, q = rot_nay(t, .06, -1300, .3); bong_san(c, 490, y - 150, 330 * em((t - .15) / .2), 72 * em((t - .15) / .2), 1.1); ve(c, min(0, y_), q); c.restore()
        if chop_: lap_lanh(c, t, ((110, 640, 1.1), (850, 640, .8), (890, 900, 1.2), (120, 1080, .7)))
    giay_mau(c, t, .34, 500, 1050, 40)
def canh_ket(c, t, ve, h, g, nhan1, nhan2, nen_="bensong", dang=("len_troi", "len_troi"), mau1=DO, co1=80, co2=96, chu2=MUC, matN="cuoi", matD="cuoi", toi=0):   # kết: nhan1=(to, nhỏ), nhan2 ở lúc h, nút giỏ lúc g
    m = May(c, kf(t, (0, 1.05), (h, 1.1, em), (h + .24, .98), (9, 1.05, em)), 540, 960)
    nen(c, m, nen_, 1420, 9, z=1.0, toi=toi)
    with m.lop(1):
        k = em((t - h) / .25); y = 1690 - 40 * k; nv(c, "T", 285, y, 1180, t, dang[0] if t > h else "xoe_phai", ("xoe_phai", h), dt="nhun", mat=matD, dau=8 if t < h else 0, bong=False); nv(c, "G", 700, y + 10, 1140, t, dang[1] if t > h else "chi_trai", ("chi_trai", h), dt="nhun", mat="goc" if t < h else matN, bong=False)
        dan(c, buc(VANG, "#D99A1E", 460), 480, 1040, 1.12, neo=(.5, 0)); ve(c, k); lap_lanh(c, t, ((90, 1080, 1), (880, 1090, 1.1), (470, 1080, .9)))
    giay_mau(c, t, h + .1, 480, 1150, 56, 1.1)
    if t < h: dan_nhan(c, t, .15, 480, 530, nhan1[0], nhan1[1], mau=mau1, co=co1, den=h)
    dan_nhan(c, t, h + .05, 480, 520, nhan2, mau=VANG, chu=chu2, co=co2)
    if t > g - .2: q = nay((t - g + .2) / .3, 1.8); nhip = max(0, math.sin((t - g) * 7)); dan(c, nut_gio(), 470, 1398, q * (1 - .06 * nhip)); tay_chi(c, 735, 1425 + 26 * (1 - nhip), q)
    dan(c, dong_nho("Quảng cáo · Ảnh thật của shop", 28), 540, 224, em(t / .2)) if t > .2 else None; toi_goc(c, .6)
@lru_cache(None)
def dien_thoai(man="#BFE3EA", ve="", w=230, h=440): return lop_svg(r_(8, 8, w, h, "#2B2F45", 34) + r_(24, 30, w - 32, h - 44, man, 20, 4) + r_(w / 2 - 22, 18, 60, 8, "#5A607C", 4, 0) + ve, w + 16, h + 16)
@lru_cache(None)
def the_anh(ten, rong=1000.0):                                    # ảnh shop để nguyên, đóng khung như tấm hình in
    a = Image.open(f"{VD}/anh/{ten}.png").convert("RGB"); k = 1400 / a.width; a = a.resize((1400, int(a.height * k)), Image.LANCZOS); v = 34; n = Image.new("RGBA", (a.width + 2 * v, a.height + 2 * v), (0, 0, 0, 0)); d = ImageDraw.Draw(n); d.rounded_rectangle((0, 0, n.width - 1, n.height - 1), 70, fill=_hex(MUC)); d.rounded_rectangle((9, 9, n.width - 10, n.height - 10), 62, fill=(255, 255, 255, 255)); m = Image.new("L", a.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, a.width - 1, a.height - 1), 44, fill=255); n.paste(a, (v, v), m); return lam_lop(n, 1.3, 0, k=n.width / rong)
def tam_hinh(c, ten, x, y, rong, rot=0.0, k=1.0, **kw): dan(c, the_anh(ten), x, y, rong / 1000 * k, rot, **kw)
@lru_cache(None)
def tim(mau="#F0525A"): return lop_svg(p_("M60 106 C10 66 4 40 14 22 C28 0 54 8 60 30 C66 8 92 0 106 22 C116 40 110 66 60 106 Z", mau), 120, 114)
def tim_bay(c, t, x, y, n=6, rong=300, k=1.0):                    # tim bay lên
    for i in range(n): u = (t * .55 + i / n) % 1; dan(c, tim((DO, "#FF8FA3")[i % 2]), x + rong * (((i * 37) % 10) / 10 - .5) + 26 * math.sin(t * 3 + i), y - 520 * u, k * (.5 + .5 * ((i * 7) % 5) / 5) * min(1, u * 6), 12 * math.sin(t * 4 + i), mo=min(1, (1 - u) * 3))
def mua_roi(c, t, n=90, mau=(205, 225, 255, 130), xien=.18):       # mưa rơi xiên
    rd = random.Random(7); q = skia.Paint(AntiAlias=True, Color=skia.Color(*mau), StrokeWidth=5, StrokeCap=skia.Paint.kRound_Cap)
    for i in range(n): x = rd.uniform(-200, 1300); v = rd.uniform(1500, 2300); L = rd.uniform(50, 120); y = (rd.uniform(0, 2100) + t * v) % 2100 - 120; c.drawLine(x - y * xien, y, x - (y + L) * xien, y + L, q)
def tich_x(c, x, y, k, ok): dan(c, dau_tich(ok), x, y, k)
def mui_ten_cong(c, x, y, k, rot, mau=DO): sv(c, p_("M0 0 C60 -90 170 -90 230 -10", s=MUC, v=38) + p_("M0 0 C60 -90 170 -90 230 -10", s=mau, v=22) + p_("M250 34 L262 -44 L196 -6 Z", mau), x, y, k, rot)
