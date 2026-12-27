"""Bối cảnh Sài Gòn vẽ thêm cho Nợ và Đời. Nạp SAU nen_viet.py (dùng chung _r, _p, _c, _svg...). Mặt đất ở y khoảng 940.
  benthanh  trước chợ Bến Thành: tháp đồng hồ, cây xanh, dòng xe máy     mở đầu, giao hàng, đi mua sắm
  bensong   bờ sông Sài Gòn chập tối: nhà cao tầng lên đèn, cầu, lục bình  hóng mát, tâm sự, ăn vặt
  comtam    xe cơm tấm vỉa hè buổi sáng: lò than, cột điện rối dây, ghế nhựa   ăn sáng, đồ bếp, đồ ăn
nen_sg(k) trả ảnh 720x1280. mua(im, t) phủ mưa rào Sài Gòn lên ảnh bất kì."""
def _cotdien(x, y0=150, y1=950, w=26):
    o = _p(f"M{x-w/2} {y1} L{x-w/2+5} {y0} H{x+w/2-5} L{x+w/2} {y1} Z", "#B9B3A8") + _r(x - 62, y0 + 34, 124, 12, "#8A7F74", 3) + _r(x - 48, y0 + 84, 96, 12, "#8A7F74", 3) + _r(x - 40, y0 + 130, 80, 66, "#A8A296", 6) + _r(x - 30, y0 + 214, 60, 40, "#6F7F8A", 5)
    for k in range(9): o += _p(f"M{x-54+k*13} {y0+34+k%2*50} Q{x-190-k*9} {y0+92+k*17} -20 {y0+20+k*20}", s="#3B2C2A", v=2.6 + k % 3) + _p(f"M{x-54+k*13} {y0+34+k%2*50} Q{x+170+k*6} {y0+100+k*15} 740 {y0+10+k*21}", s="#3B2C2A", v=2.6 + k % 3)
    return o + "".join(_c(x + a, y0 + 150 + b, r, "none", 3.5) for a, b, r in ((-34, 0, 24), (-30, 8, 32), (36, 14, 22)))      # cuộn dây thừa
def _xemay(x, y, s, mau, ao, non, lat=1, cho=""):
    o = _c(-62, -26, 26, "#3F3B3D", 5) + _c(-62, -26, 10, "#D9D2C6", 3) + _c(66, -26, 26, "#3F3B3D", 5) + _c(66, -26, 10, "#D9D2C6", 3)
    o += _p("M-84 -56 Q-70 -78 -20 -72 L10 -62 L34 -92 L52 -90 L66 -48 L36 -34 H-24 Q-48 -58 -84 -56 Z", mau, 4.5) + _p("M32 -98 L58 -104", v=6) + _p("M-44 -74 Q-44 -132 -14 -136 Q14 -132 8 -104 L42 -98 L38 -86 L-2 -86 L12 -58 L4 -36 H-12 L-10 -58 L-40 -66 Z", ao, 4) + _c(-8, -150, 19, "#F2C49A", 4) + _p("M-29 -150 Q-29 -178 -6 -176 Q16 -174 15 -152 Z", non, 4) + _p("M-2 -146 H13 V-138 H0 Z", "#BFE3EA", 3)
    if cho == "thung": o += _r(-104, -134, 52, 56, "#F0A13C", 5) + _p("M-78 -134 V-78", s="#FFE36B", v=6)
    if cho == "hoa": o += _r(-100, -104, 46, 32, "#8A5A3C", 5) + "".join(_c(a, b, 11, c, 3) for a, b, c in ((-96, -116, "#F48FB1"), (-78, -126, "#FFD42E"), (-62, -114, "#E2483D"), (-80, -108, "#fff")))
    return f'<g transform="translate({x} {y}) scale({s*lat} {s})">{o}</g>'
def _cayto(x, y, s=1.0):       # cây sao, cây dầu cao vút ngoài phố
    return _p(f"M{x-15*s} {y} L{x-9*s} {y-330*s} H{x+9*s} L{x+17*s} {y} Z", "#A08872") + "".join(_c(x + a * s, y - b * s, r * s, c, 4) for a, b, r, c in ((-46, 360, 56, "#4B9155"), (48, 372, 60, "#4B9155"), (0, 432, 70, "#5DAE5B"), (-20, 340, 44, "#6BBB66"))) + "".join(_p(f"M{x+a*s} {y-b*s} q14 -16 28 0", s="#3C7A48", v=3) for a, b in ((-60, 372), (24, 392), (-10, 450), (-34, 338)))
def _bantron(x, y, s=1.0):     # bàn nhựa thấp
    return _p(f"M{x-40*s} {y-58*s} L{x-52*s} {y} M{x+40*s} {y-58*s} L{x+52*s} {y}", s="#4E3229", v=13 * s) + _p(f"M{x-40*s} {y-58*s} L{x-52*s} {y} M{x+40*s} {y-58*s} L{x+52*s} {y}", s="#3E8FD0", v=7 * s) + _r(x - 76 * s, y - 78 * s, 152 * s, 22 * s, "#4DA3E2", 9)
def _tinh_sg(k):
    if k == "benthanh":
        o = _r(0, 0, W, H, "url(#a)", 0, 0) + "".join(_p(f"M{x} {y} q26 -36 62 -12 q30 -40 70 -4 q40 -6 40 24 H{x} Z", "#fff", 0, them='opacity=".9"') for x, y in ((30, 220), (520, 170)))
        o += _r(20, 470, 70, 330, "#BCD9DF", 4, 3) + _r(96, 400, 62, 400, "#CFE3DC", 4, 3) + _r(566, 430, 70, 370, "#BCD9DF", 4, 3) + _r(642, 500, 90, 300, "#D9DDE6", 4, 3) + "".join(_r(a, b, 15, 20, "#8FBAC8", 2, 0) for a in (30, 56, 106, 130, 576, 604, 654, 684) for b in range(530, 780, 42))
        o += _r(-20, 700, 760, 190, "#F3D9A0") + _p("M-30 704 L10 640 H710 L750 704 Z", "#C8553A", 5) + "".join(_p(f"M{x} 652 L{x-8} 700", s="#8E3524", v=3) for x in range(24, 720, 24))
        o += "".join(_p(f"M{x} 890 V790 Q{x+34} 748 {x+68} 790 V890 Z", "#7A4A34", 4) + _p(f"M{x+4} 806 H{x+64}", s="#E2483D" if (x // 90) % 2 else "#3E9ED0", v=16) for x in (8, 98, 188, 466, 556, 646))
        o += _r(272, 470, 176, 424, "#F7E2B0", 4, 5) + _r(258, 640, 204, 18, "#E3BE78", 4) + _r(262, 456, 196, 20, "#E3BE78", 4) + _p("M250 458 L300 388 H420 L470 458 Z", "#C8553A", 5) + "".join(_p(f"M{a} 394 L{b} 452", s="#8E3524", v=3) for a, b in ((312, 280), (336, 316), (360, 360), (384, 404), (408, 440))) + _r(336, 352, 48, 38, "#F7E2B0", 3) + _p("M326 354 L360 316 L394 354 Z", "#C8553A") + _p("M360 316 V286", v=4) + _p("M360 288 L394 298 L360 310 Z", "#E2483D", 3) + f'<path d="M{374} {294} l1.6 3.4 3.7 .4 -2.8 2.5 .8 3.7 -3.3 -1.9 -3.3 1.9 .8 -3.7 -2.8 -2.5 3.7 -.4 Z" fill="#FFD42E"/>'
        o += _c(360, 580, 46, "#FFFDF4", 6) + "".join(_p(f"M{360+38*math.sin(q*.5236):.1f} {580-38*math.cos(q*.5236):.1f} L{360+(32 if q%3 else 27)*math.sin(q*.5236):.1f} {580-(32 if q%3 else 27)*math.cos(q*.5236):.1f}", v=4) for q in range(12)) + _p("M360 580 V552 M360 580 L380 591", v=6) + _bien(280, 482, 160, 40, "CHỢ BẾN THÀNH", "#B8392F", "#FFE9A8").replace(f'font-size="{40*.6}"', 'font-size="19"') + _p("M312 894 V778 Q360 716 408 778 V894 Z", "#6B4030", 5) + _p("M322 800 H398", s="#FFD42E", v=12) + _p("M322 816 H398", s="#E2483D", v=8)
        o += _cayto(56, 900, .98) + _cayto(664, 900, 1.02) + _r(0, 884, W, 30, "#D9C7AE", 0) + _r(0, 912, W, H, "#8E8A8C", 0) + "".join(_p(f"M{x} 978 H{x+78}", s="#F4EFE4", v=9) for x in range(-20, 740, 150)) + _r(0, 1000, W, 18, "#E9DCC4", 0) + _r(0, 1018, W, H, "#D8B59A", 0, 0) + "".join(_p(f"M{x} 1018 L{(x-360)*1.5+360} 1280", s="#B98F72", v=3) for x in range(-160, 900, 66)) + _p("M0 1058 H720 M0 1118 H720 M0 1198 H720", s="#B98F72", v=3)
        o += _xemay(90, 962, .72, "#3E9ED0", "#F08A3C", "#E2483D", 1, "thung") + _xemay(372, 956, .66, "#E2483D", "#8CC7A0", "#fff", 1) + _xemay(640, 964, .74, "#7A6BC0", "#F48FB1", "#FFD42E", 1, "hoa"); return o, _lg("a", "#7CC8EC", "#DDF2F4")
    if k == "bensong":
        rd = random.Random(8); o = _r(0, 0, W, H, "url(#a)", 0, 0) + _c(560, 300, 44, "#FFF2C9", 0) + "".join(_c(rd.randint(0, W), rd.randint(30, 330), 2.4, "#FFF6DA", 0) for _ in range(26))
        def nha(x, w, h, m, sang="#FFD978"):
            q = _r(x, 760 - h, w, h, m, 3, 3)
            return q + "".join(_r(a, b, 9, 12, sang if rd.random() < .62 else "#4C5584", 1, 0) for a in range(int(x + 9), int(x + w - 12), 17) for b in range(int(760 - h + 14), 744, 24))
        o += "".join(nha(*a) for a in ((-10, 74, 210, "#4B4F86"), (62, 58, 300, "#565A95"), (232, 60, 190, "#4B4F86"), (292, 70, 270, "#5D62A0"), (372, 52, 200, "#4B4F86"), (640, 90, 240, "#4B4F86")))
        o += _p("M126 760 C118 600 132 480 168 372 C204 470 222 610 214 760 Z", "#6C78B8", 4) + _c(214, 520, 34, "#8791CC", 4, 9) + "".join(_p(f"M{170-d*.32:.0f} {400+d} H{170+d*.26:.0f}", s="#FFE39A", v=4) for d in range(20, 340, 26))      # tháp búp sen có sân đáp
        o += "".join(_r(500 + a, 760 - h, w, h, "#6F6BB4", 3, 4) for a, w, h in ((-46, 40, 300), (6, 40, 350), (-28, 56, 420), (-14, 28, 490))) + _p("M500 270 V206", v=5) + "".join(_p(f"M{x} {y} V744", s="#FFDF8E", v=4, them='stroke-dasharray="9 11"') for x, y in ((468, 480), (482, 360), (500, 290), (518, 360), (532, 430)))      # tòa tháp cao nhất, bó ống
        o += _r(0, 758, W, 170, "url(#b)", 0, 0) + _p("M0 758 H720", v=4) + "".join(_p(f"M{x} {y} h{w}", s=c, v=5, them='opacity=".75"') for x, y, w, c in [(rd.randint(-10, 660), rd.randint(774, 900), rd.randint(18, 74), rd.choice(("#FFD978", "#F7A56C", "#A7B4F0"))) for _ in range(34)])
        o += _p("M180 812 Q196 786 250 786 H398 Q430 790 440 812 L420 836 H206 Z", "#F6EBD8", 4) + _r(222, 762, 170, 26, "#E2483D", 6) + "".join(_c(x, 800, 7, "#FFD978", 2) for x in range(222, 420, 26))      # tàu nhà hàng
        o += "".join(_p(f"M{x} {y} q-16 -24 -26 -4 q14 4 26 4 q4 -26 20 -18 q-4 16 -20 18 Z", "#5DAE5B", 3) + _c(x + 2, y - 16, 5, "#C9A5E8", 2) for x, y in ((60, 880), (108, 896), (610, 872), (660, 892)))      # lục bình
        o += _r(0, 926, W, H, "#C99C84", 0, 0) + _p("M0 928 H720", v=5) + "".join(_p(f"M{x} 940 L{(x-360)*1.9+360} 1280", s="#A97C68", v=3) for x in range(-100, 860, 60)) + "".join(_p(f"M0 {y} H720", s="#A97C68", v=3) for y in (976, 1034, 1116, 1220))
        o += "".join(_r(x, 836, 12, 100, "#3E4C6B", 3) for x in range(16, 720, 112)) + _r(-10, 826, 740, 14, "#55678F", 5) + _r(-10, 876, 740, 9, "#55678F", 4) + _r(-10, 924, 740, 14, "#7E8CB0", 3)
        o += _p("M654 940 V470", v=17) + _p("M654 940 V470", s="#3E4C6B", v=10) + _p("M654 474 q-6 -34 -50 -34", v=14) + _p("M654 474 q-6 -34 -50 -34", s="#3E4C6B", v=7) + _c(598, 452, 24, "#FFF0B0", 4) + _c(598, 452, 78, "#FFE9A0", 0).replace("/>", ' opacity=".22"/>'); return o, _lg("a", "#2F3570", "#8A5C9C", "#F59A6B", "#FFC98A") + _lg("b", "#B57A86", "#4A5A96")
    if k == "comtam":
        o = _r(0, 0, W, H, "url(#a)", 0, 0) + _r(-20, 210, 330, 740, "#8ED0BE") + _r(-20, 210, 330, 24, "#5FAE9A") + _r(-20, 548, 330, 20, "#5FAE9A") + _cuaso(24, 290, 120, 140) + _cuaso(172, 290, 120, 140) + _bancong(6, 490, 296) + _cay(40, 490, .75) + _cay(258, 490, .8, "#5B97D3")
        o += _r(310, 270, 430, 680, "#F4B6A0") + _r(310, 270, 430, 22, "#D98870") + _r(310, 560, 430, 18, "#D98870") + _cuaso(372, 340, 130, 150, "#F6DE9A", "#A85B3A") + _cuaso(560, 340, 130, 150, "#F6DE9A", "#A85B3A") + "".join(_r(x, 620, 172, 330, "#8A9AA2", 3) + "".join(_p(f"M{x+4} {y} H{x+168}", s="#6E7F88", v=3) for y in range(640, 945, 18)) for x in (330, 540))
        o += _r(-20, 610, 330, 340, "#F7E7C8", 0) + "".join(_r(x, y, 34, 34, "#8CC7D6", 2, 2) for x in (0, 40, 80, 240, 280) for y in range(790, 940, 40)) + _cotdien(596)
        o += _p("M-20 612 H330 L356 684 H-20 Z", "#3E7FC4", 5) + "".join(_p(f"M{x} 615 H{x+34} L{x+42} 681 H{x+6} Z", "#FFF3E0", 0) for x in (8, 80, 152, 224, 292)) + _r(0, 948, W, H, "#C9B7A4", 0, 0) + _p("M0 948 H720", v=5) + "".join(_p(f"M{x} 950 L{(x-360)*1.8+360} 1280", s="#A99480", v=3) for x in range(-120, 880, 70)) + "".join(_p(f"M0 {y} H720", s="#A99480", v=3) for y in (992, 1056, 1146))
        # xe cơm tấm
        o += _bien(14, 500, 292, 62, "CƠM TẤM", "#D93B3B", "#FFE36B") + _c(74, 940, 25, "#3F3B3D", 5) + _c(74, 940, 9, "#D9D2C6", 3) + _c(262, 940, 25, "#3F3B3D", 5) + _c(262, 940, 9, "#D9D2C6", 3) + _r(28, 838, 284, 86, "#E8ECEE", 6, 5) + _bien(40, 850, 260, 62, "SƯỜN BÌ CHẢ", "#D93B3B", "#FFE36B") + _r(34, 722, 206, 116, "#D8F0F4", 5, 5) + _p("M34 780 H240", v=3) + "".join(_p(f"M{x} 774 q6 -34 34 -30 q24 6 14 30 Z", "#B5652F", 3) + _p(f"M{x+12} 762 l14 -12 M{x+22} 768 l14 -12", s="#6E3417", v=3) for x in (44, 106, 170)) + _p("M52 836 q34 -44 70 0 Z", "#FFFDF6", 3) + "".join(_c(x, 822, 13, "#FFF", 3) + _c(x, 822, 6, "#FFC23C", 0) for x in (150, 182, 214)) + _p("M52 744 L64 818", s="#DDF3F5", v=0)
        o += _r(326, 868, 96, 26, "#6B5A54", 4) + _p("M338 894 L330 948 M410 894 L418 948", v=6) + "".join(_p(f"M{x} 868 q4 -18 22 -16 q12 4 6 16 Z", "#B5652F", 3) for x in (334, 362, 390)) + "".join(_c(x, 884, 4, "#FF8A3C", 0) for x in (342, 360, 378, 398, 408))      # lò than nướng sườn
        o += "".join(_p(f"M{x} 846 q-16 -30 2 -56 q18 -28 0 -62", s="#FFFFFF", v=11, them='opacity=".6"') for x in (350, 378, 404)) + _bantron(620, 1020, .95) + _r(588, 922, 13, 26, "#D9803C", 3, 3) + _r(608, 926, 11, 21, "#E2483D", 3, 3) + _c(648, 944, 25, "#fff", 3, 7) + _ghe(696, 1056, .8, "#3E9ED0"); return o, _lg("a", "#FFE2A8", "#FFF4DC")
    raise KeyError(k)
_sg = {}
def nen_sg(k):
    if k not in _sg: b, df = _tinh_sg(k); _sg[k] = _svg(b, defs=df)
    return _sg[k]
def mua(im, t, manh=1.0):
    """Mưa rào: vệt mưa rơi xiên và giọt bắn dưới đất, phủ lên ảnh RGBA bất kì cỡ."""
    w, h = im.size; s = w / 720; L = Image.new("RGBA", im.size, (52, 74, 104, int(58 * manh))); d = ImageDraw.Draw(L); rd = random.Random(3)
    for _ in range(int(150 * manh)):
        x, y, v, l = rd.random() * 1.2, rd.random(), 1.5 + rd.random(), 46 + 40 * rd.random(); y = (y + t * v) % 1.1 - .05; X, Y = (x - .1 - y * .12) * w, y * h; d.line((X, Y, X - l * .13 * s, Y + l * s), fill=(226, 240, 250, 165), width=max(1, int(3 * s)))
    for _ in range(int(46 * manh)):
        x, y, u = rd.random() * w, h * (.76 + .24 * rd.random()), (rd.random() + t * 2.3) % 1; r = (5 + 17 * u) * s; d.ellipse((x - r, y - r * .34, x + r, y + r * .34), outline=(235, 246, 252, int(190 * (1 - u))), width=max(1, int(2.5 * s)))
    im.alpha_composite(L); return im
