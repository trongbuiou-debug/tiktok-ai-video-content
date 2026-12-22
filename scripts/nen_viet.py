"""Nền đậm chất Việt Nam, tự vẽ hoàn toàn (không dùng hình của ai). engine.py nạp file này, không chạy riêng.

nen(im, "hem", t) dán nền có chuyển động lên im. Các loại:
  hem     hẻm Sài Gòn: nhà ống, dây điện, bảng hiệu, đồ phơi, xe máy chạy ngang     chuyện hàng xóm, đồ công nghệ, giao hàng
  cho     chợ: dù bạt màu, sạp rau trái, nón lá, đèn dây                          đồ bếp, đồ ăn, trả giá, săn hàng rẻ
  caphe   cà phê cóc: tường vàng cũ, ghế nhựa đỏ, phin cà phê, cây bàng           tám chuyện, hẹn hò, đồ cá nhân
  nha     sân nhà mái ngói miền Tây: gạch tàu, lu nước, bụi chuối, dừa, mai vàng   chuyện với má, đồ gia dụng, Tết
  loto    sân khấu hội chợ lô tô: màn nhung, đèn chạy, cờ dây                      lộ sản phẩm, chốt đơn, tấu hài
  phong   phòng trọ: tường hai màu, cửa sổ song sắt ban đêm, lịch bloc, quạt máy, thằn lằn, gạch bông   chuyện một mình, thói quen xấu, hàng xóm nghe lén
  vanphong công ty nhỏ: tủ hồ sơ, đồng hồ, bằng khen, bình nước, mèo thần tài          chuyện sếp và nhân viên, tăng ca
  dalat   đồi thông Đà Lạt: sương trôi, nhà gỗ, cẩm tú cầu                         đi chơi, lạnh, sương mờ
  song    miền sông nước: ghe chợ nổi, dừa nước, cầu khỉ                          đồ câu, đi chơi, mát mẻ
  coxua   trường quay định giá đồ cổ: tủ gốm, lồng đèn, câu đối, bảng tên            khoe đồ cũ, họp báo, trao giải, chuyện lố
  xedo    trong xe đò: cửa sổ cảnh chạy ngang, ghế nệm, rèm, quạt, bao đồ            đi đường xa, xóc, về quê, đồ mang theo
  hutieu  quán hủ tiếu: tủ kính, nồi nước lèo bốc khói, bảng giá                    ăn uống, tin nóng, tám chuyện
mo=0..1 làm nhạt nền cho nhân vật nổi lên. Mặt đất bắt đầu ở y khoảng 930; chừa y dưới 200 cho phụ đề."""
import cairosvg as _cs, io as _io
_IN = "#4E3229"; _nv = {}
def _svg(body, w=W, h=H, defs=""):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{defs}</defs><g stroke-linejoin="round" stroke-linecap="round">{body}</g></svg>'
    return Image.open(_io.BytesIO(_cs.svg2png(bytestring=s.encode()))).convert("RGBA")
def _lg(i, *c, ngang=False):
    n = len(c) - 1; return f'<linearGradient id="{i}" x1="0" y1="0" x2="{int(ngang)}" y2="{int(not ngang)}">' + "".join(f'<stop offset="{k / n}" stop-color="{x}"/>' for k, x in enumerate(c)) + '</linearGradient>'
def _r(x, y, w, h, f, r=0, v=4, them=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"' + (f' stroke="{_IN}" stroke-width="{v}"' if v else "") + f' {them}/>'
def _p(d, f="none", v=4, s=_IN, them=""): return f'<path d="{d}" fill="{f}"' + (f' stroke="{s}" stroke-width="{v}"' if v else "") + f' {them}/>'
def _c(x, y, r, f, v=4, ry=None): return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry or r}" fill="{f}"' + (f' stroke="{_IN}" stroke-width="{v}"' if v else "") + '/>'
def _chu(x, y, s, t, f="#fff", xoay=0): return f'<text x="{x}" y="{y}" font-family="Baloo 2" font-weight="800" font-size="{s}" fill="{f}" text-anchor="middle" transform="rotate({xoay} {x} {y})">{t}</text>'
def _bien(x, y, w, h, t, mau, chu="#fff", doc=False):   # bảng hiệu
    if not doc: return _r(x, y, w, h, mau, 8) + _r(x + 6, y + 6, w - 12, h - 12, "none", 5, 2, 'stroke-opacity=".35"') + _chu(x + w / 2, y + h * .71, h * .6, t, chu)
    return _r(x, y, w, h, mau, 8) + "".join(_chu(x + w / 2, y + 34 + k * (h - 20) / len(t), w * .62, c, chu) for k, c in enumerate(t))
def _cuaso(x, y, w, h, kinh="#8CC7D6", khung="#3F8F86"):
    return _r(x, y, w, h, khung, 4) + _r(x + 7, y + 7, w / 2 - 10, h - 14, kinh, 2, 3) + _r(x + w / 2 + 3, y + 7, w / 2 - 10, h - 14, kinh, 2, 3) + _p(f"M{x+13} {y+h*.5} L{x+w*.32} {y+14}", s="#DDF3F5", v=5)
def _bancong(x, y, w, h=52):
    return "".join(_p(f"M{x+k} {y} V{y+h}", v=4) for k in range(8, int(w), 17)) + _r(x - 6, y - 5, w + 12, 10, "#F2E6D2", 3) + _r(x - 6, y + h - 2, w + 12, 13, "#E9D3B4", 3)
def _cay(x, y, s=1.0, chau="#C9623F", la="#4FA05A"):    # chậu kiểng
    return "".join(_p(f"M{x} {y-28*s} Q{x+a*18*s} {y-(66+10*(k%2))*s} {x+a*40*s} {y-(70-abs(a)*12)*s} Q{x+a*22*s} {y-40*s} {x} {y-28*s} Z", la if k % 2 else "#6BBB66", 3) for k, a in enumerate((-1.1, 1.1, -.55, .55, .05))) + _p(f"M{x-21*s} {y-30*s} H{x+21*s} L{x+15*s} {y} H{x-15*s} Z", chau, 3.5)
def _ghe(x, y, s=1.0, m="#E2483D"):       # ghế nhựa đẩu
    return _p(f"M{x-27*s} {y-52*s} L{x-37*s} {y} H{x-25*s} L{x-17*s} {y-30*s} H{x+17*s} L{x+25*s} {y} H{x+37*s} L{x+27*s} {y-52*s} Z", m) + _r(x - 31 * s, y - 62 * s, 62 * s, 14 * s, m, 6) + _p(f"M{x-19*s} {y-57*s} H{x+6*s}", s="#FFA79B", v=3)
def _dua(x, y, s=1.0, cao=420, ngh=60):   # cây dừa
    tx, ty = x + ngh * s, y - cao * s; o = _p(f"M{x-15*s} {y} Q{x+4*s} {y-cao*.5*s} {tx-8*s} {ty} L{tx+9*s} {ty} Q{x+30*s} {y-cao*.45*s} {x+19*s} {y} Z", "#B98A5A")
    o += "".join(_p(f"M{x-10*s+ngh*s*(k/9)**1.6} {y-cao*s*k/9} q14 8 26 0", v=3) for k in range(1, 9))
    for a, b in ((-150, 60), (150, 50), (-120, -40), (125, -48), (-55, -95), (60, -100), (-70, 110), (78, 104)):
        o += _p(f"M{tx} {ty} Q{tx+a*.55*s} {ty+(b*.4-46)*s} {tx+a*s} {ty+b*s} Q{tx+a*.5*s} {ty+(b*.5-6)*s} {tx} {ty} Z", "#5DAE5B" if b < 40 else "#47954F", 3.5)
    return o + "".join(_c(tx + a * s, ty + 13 * s, 12 * s, "#8CBF4A", 3) for a in (-13, 9))
def _chuoi(x, y, s=1.0):                  # bụi chuối
    o = "".join(_p(f"M{x+a*.2*s} {y-150*s} Q{x+a*.4*s} {y+(b-60)*s} {x+a*s} {y+b*s} Q{x+a*.95*s} {y+(b+80)*s} {x+a*.2*s} {y-130*s} Z", m, 3.5) + _p(f"M{x+a*.2*s} {y-142*s} Q{x+a*.55*s} {y+(b-14)*s} {x+a*.96*s} {y+(b+10)*s}", s="#CDE79A", v=3) for a, b, m in ((-150, -190, "#6DBB55"), (140, -210, "#5CAB50"), (-90, -300, "#7CC75E"), (100, -310, "#6DBB55"), (-125, -90, "#5CAB50"), (128, -100, "#7CC75E")))
    return _p(f"M{x-17*s} {y} L{x-11*s} {y-170*s} H{x+11*s} L{x+17*s} {y} Z", "#B9CF77") + o
def _mai(x, y, s=1.0, n=46):              # mai vàng trong chậu
    rd = random.Random(4); br = [(0, -60, -14, -170), (-14, -170, -80, -260), (-14, -170, 50, -270), (-80, -260, -120, -300), (50, -270, 100, -320), (-30, -200, -10, -330), (30, -230, 95, -240)]
    o = "".join(_p(f"M{x+a*s} {y+b*s} L{x+c*s} {y+d*s}", s="#7A5136", v=11 * s) for a, b, c, d in br)
    for _ in range(n):
        a, b, c, d = rd.choice(br[1:]); u = rd.random(); X, Y = x + (a + (c - a) * u + rd.randint(-22, 22)) * s, y + (b + (d - b) * u + rd.randint(-20, 20)) * s
        o += "".join(_c(X + 8 * s * math.cos(q * 1.257), Y + 8 * s * math.sin(q * 1.257), 6.5 * s, "#FFD42E", 0) for q in range(5)) + _c(X, Y, 3.6 * s, "#E8902A", 0)
    return o + _p(f"M{x-58*s} {y-66*s} H{x+58*s} L{x+42*s} {y} H{x-42*s} Z", "#3E77B6") + _r(x - 64 * s, y - 78 * s, 128 * s, 18 * s, "#5B97D3", 5) + _p(f"M{x-30*s} {y-34*s} q15 -18 30 0 t30 0", s="#fff", v=4)
def _ngoi(x, y, w, h, l=60):              # mái ngói
    o = _p(f"M{x} {y+h} L{x+l} {y} H{x+w-l} L{x+w} {y+h} Z", "#C8553A", 6)
    for k in range(1, 5):
        yy = y + h * k / 5; e = l * (1 - k / 5); o += "".join(_p(f"M{q} {yy-6} q13 18 26 0", s="#8E3524", v=4) for q in range(int(x + e + 8), int(x + w - e - 26), 26))
    return o + _r(x + l - 14, y - 12, w - 2 * l + 28, 18, "#A5402B", 8) + _r(x - 8, y + h - 6, w + 16, 14, "#A5402B", 6)
def _gach(y0, m1, m2, vach):              # nền gạch phối cảnh
    o = _r(0, y0, W, H - y0, m1, 0, 0); hang = [0, 34, 80, 140, 218, 320, 450]
    for k in range(6):
        for q in range(-9, 10):
            if (k + q) % 2 == 0:
                f = lambda c, yy: 360 + c * 92 * (1 + yy / 190)
                a, b = hang[k], hang[k + 1]; o += f'<path d="M{f(q,a)} {y0+a} L{f(q+1,a)} {y0+a} L{f(q+1,b)} {y0+b} L{f(q,b)} {y0+b} Z" fill="{m2}"/>'
    return o + _p(f"M0 {y0} H{W}", s=vach, v=6)

def _tinh(k):
    """Phần đứng yên của nền."""
    if k == "hem":
        o = _r(0, 0, W, H, "url(#a)", 0, 0) + _c(590, 250, 70, "#FFF3C4", 0) + _p("M40 300 q30 -40 70 -14 q34 -44 78 -4 q44 -8 44 24 H40 Z", "#fff", 0, them='opacity=".85"')
        o += _r(250, 420, 90, 420, "#BFD8C4", 0, 3) + _r(330, 370, 80, 470, "#F0CFA8", 0, 3) + _r(400, 450, 80, 400, "#D8B8C8", 0, 3) + "".join(_r(a, b, 24, 34, "#7FB2BE", 2, 3) for a in (266, 300, 346, 376, 416, 446) for b in (480, 560, 640, 720))
        o += _r(-20, 250, 250, 720, "#F6C65B") + _r(-20, 250, 250, 26, "#E09B3A") + _r(-20, 556, 250, 22, "#E09B3A") + _cuaso(40, 330, 130, 130) + _bancong(16, 500, 190) + _cay(36, 500, .75) + _cay(180, 500, .7, "#5B97D3")
        o += _r(20, 740, 190, 230, "#6C8F88") + "".join(_p(f"M{x} 742 V968", s="#547570", v=3) for x in range(36, 205, 17)) + _p("M-20 690 H236 L252 748 H-20 Z", "#E2483D") + "".join(_p(f"M{x} 692 H{x+30} L{x+36} 746 H{x+4} Z", "#FFF3E0", 0) for x in (14, 78, 142, 202)) + _bien(18, 606, 194, 62, "TIỆM CÔ BA", "#2F7F6D", "#FFE9A8")
        o += _r(500, 190, 250, 780, "#7CC5B4") + _r(500, 190, 250, 24, "#4E9D8D") + _r(500, 520, 250, 22, "#4E9D8D") + _cuaso(552, 270, 130, 150, "#F6DE9A", "#A85B3A") + _bancong(520, 462, 220) + _cay(700, 462, .85) + _bien(462, 560, 58, 210, "PHỞ", "#D93B3B", "#FFE36B", True)
        o += _r(530, 600, 200, 370, "#FFE7BD") + _r(552, 650, 160, 320, "#8A5A3C") + _r(562, 662, 66, 296, "#A87148", 0, 3) + _r(636, 662, 66, 296, "#A87148", 0, 3) + _p("M512 596 H740 V640 H500 Z", "#F08A3C")
        o += _r(0, 940, W, H, "#B9AFA6", 0, 0) + _p("M250 940 L-60 1280 H790 L470 940 Z", "#A3978E", 0) + _p(f"M0 940 H{W}", s="#8C7F77", v=6) + "".join(_p(f"M{a} {b} q40 -8 90 2", s="#8C7F77", v=4) for a, b in ((90, 1010), (420, 1060), (200, 1180), (520, 1230), (30, 1110)))
        o += _r(452, 180, 20, 790, "#8D8278") + _r(412, 226, 100, 12, "#8D8278", 2) + _r(420, 292, 84, 12, "#8D8278", 2) + _r(434, 330, 56, 74, "#6F7F86", 6) + _cay(60, 975, 1.1) + _cay(690, 985, 1.2, "#3E77B6")
        for a, b, c in ((232, 40, 0), (246, 60, 12), (298, 34, 6), (238, 90, 30), (300, 74, 40)): o += _p(f"M-10 {a-20} Q230 {a+b+30} 462 {a} Q600 {a+b} 730 {a-30+c}", s="#3B3431", v=3.5)
        o += _p("M440 238 c-40 60 60 80 20 20 c-30 -30 -50 60 20 46", s="#3B3431", v=4); return o, _lg("a", "#8FD3EE", "#D8F0EA", "#FFF0CF")
    if k == "cho":
        o = _r(0, 0, W, H, "url(#a)", 0, 0) + "".join(_p(f"M{x} 470 V250 l38 -26 l38 26 V470 Z", m, 3) for x, m in ((0, "#E9C79A"), (76, "#D8B08C"), (590, "#D8B08C"), (650, "#E9C79A")))
        o += _r(170, 270, 380, 190, "#F3D9A6") + _p("M150 276 L200 214 H520 L570 276 Z", "#C8553A", 5) + _bien(236, 292, 248, 64, "CHỢ XÓM", "#B8342F", "#FFE36B") + "".join(_p(f"M{x} 460 V400 a28 28 0 0 1 56 0 V460 Z", "#8A6A4C") for x in (196, 332, 468))
        def du(x, y, r, a, b):   # dù chợ
            q = f"M{x-r} {y} Q{x} {y-r*1.05} {x+r} {y} "; s = r * 2 / 6
            return _r(x - 5, y - 8, 10, 330, "#9A7B5C", 0, 3) + _p(q + "Z", a, 0) + "".join(_p(f"M{x-r+k*s} {y} Q{x-r*.42+k*s*.42} {y-r*.62} {x} {y-r*.53} Q{x-r*.42+(k+1)*s*.42} {y-r*.62} {x-r+(k+1)*s} {y} Z", b, 0) for k in (1, 3, 5)) + _p(q + "Z", "none", 5) + "".join(_p(f"M{x-r+k*s} {y} q{s/2} 26 {s} 0", a if k % 2 == 0 else b) for k in range(6))
        o += du(130, 520, 170, "#E2483D", "#FFF3E0") + du(600, 500, 180, "#2E8FC4", "#FFE36B") + du(365, 610, 128, "#43A35E", "#FFF3E0")
        def nguoi(x, y, m, da="#F2C49A"): return _p(f"M{x-52} {y+130} Q{x-52} {y+44} {x} {y+44} Q{x+52} {y+44} {x+52} {y+130} Z", m) + _c(x, y + 18, 30, da) + _p(f"M{x-13} {y+20} q5 -7 10 0 M{x+4} {y+20} q5 -7 10 0 M{x-7} {y+31} q7 7 14 0", v=3) + _p(f"M{x-62} {y+8} L{x} {y-46} L{x+62} {y+8} Q{x} {y+22} {x-62} {y+8} Z", "#F6E2A8") + _p(f"M{x-34} {y+8} L{x} {y-42} L{x+34} {y+8}", s="#D7B86C", v=2.5)
        o += nguoi(108, 660, "#B567A6") + nguoi(626, 650, "#3E9E8C")
        o += _r(-10, 780, 270, 170, "#B9824F") + _r(470, 770, 270, 180, "#B9824F") + "".join(_p(f"M{x} 790 V946", s="#93613A", v=4) for x in (50, 110, 170, 230, 530, 590, 650, 706)) + _r(-16, 770, 286, 22, "#D8A468", 6) + _r(462, 760, 286, 22, "#D8A468", 6)
        o += "".join(_c(22 + q * 34, 758 - (k % 2) * 3 - k * 24, 18, m, 3.5) for k in range(2) for q, m in enumerate(("#F08A3C",) * (4 - k))) + "".join(_c(180 + q * 30, 758 - k * 22, 16, "#E2483D", 3.5) for k in range(2) for q in range(3 - k)) + "".join(_p(f"M{490+q*36} 760 q-22 -40 0 -54 q22 14 0 54 Z", "#66B354", 3.5) for q in range(4)) + "".join(_p(f"M{640+q*28} 760 q-14 -34 12 -46 q22 16 4 46 Z", "#8D56A8", 3.5) for q in range(4))
        o += _r(20, 816, 96, 44, "#FFF8E8", 5) + _chu(68, 848, 28, "15K/KÝ", "#D93B3B") + _r(590, 812, 116, 44, "#FFF8E8", 5) + _chu(648, 844, 28, "HỔNG BỚT", "#D93B3B").replace('28"', '22"')
        o += _gach(950, "#D7BE9E", "#CBAF8C", "#8F7154"); return o, _lg("a", "#FFE1A0", "#FFD2B0", "#FBE7C8")
    if k == "caphe":
        o = _r(0, 0, W, H, "url(#a)", 0, 0) + "".join(_p(d, "#E8B04A", 0, them='opacity=".55"') for d in ("M0 300 q80 30 60 90 q-20 60 -60 50 Z", "M430 210 q70 -20 110 20 q-10 60 -70 50 q-50 -20 -40 -70 Z", "M560 700 q70 -30 160 20 v90 q-110 10 -160 -110 Z")) + _p("M250 760 h70 v26 h-70 Z M320 786 h60 v26 h-60 Z M190 812 h70 v26 h-70 Z", "#C97F56", 2.5, them='opacity=".8"')
        o += _r(60, 250, 200, 290, "#4F9A8E", 6) + "".join(_r(a, 266, 84, 258, "#69B3A6", 3, 3) + "".join(_p(f"M{a+10} {y} H{a+74}", s="#4F9A8E", v=5) for y in range(284, 520, 19)) for a in (70, 166)) + _r(44, 536, 232, 18, "#E9D3B4", 4) + _cay(96, 536, .8) + _cay(150, 536, .7, "#5B97D3") + _cay(216, 536, .85, "#E9B23F")
        o += _r(330, 292, 180, 236, "#3A4A44", 8) + _r(338, 300, 164, 220, "none", 5, 3, 'stroke-opacity=".5"') + _chu(420, 344, 34, "CÀ PHÊ", "#FFE36B") + "".join(_chu(420, 384 + q * 34, 24, s, "#F4F1E4") for q, s in enumerate(("Đen đá", "Sữa đá", "Bạc xỉu", "Chịu: hông")))
        o += _r(560, 380, 190, 560, "#B9824F") + _p("M540 376 H760 V300 L556 330 Z", "#E2483D", 5) + "".join(_p(f"M{x} {330-(x-556)*.147} l46 -7 l-2 {52+(x-556)*.147} h-48 Z", "#FFF3E0", 0) for x in (582, 676)) + _r(572, 400, 170, 150, "#6B4630") + _r(572, 548, 176, 18, "#D8A468", 3)
        o += "".join(_r(584 + q * 42, 446, 30, 100, m, 5, 3) + _r(590 + q * 42, 430, 18, 20, "#F2E6D2", 3, 3) for q, m in enumerate(("#8A4B2A", "#E9B23F", "#66B354", "#D8584E"))) + "".join(_p(f"M{x} 580 V936", s="#93613A", v=4) for x in (600, 650, 700))
        o += _p("M-20 960 Q22 700 -10 420 L40 410 Q70 700 78 960 Z", "#9A7350", 5) + "".join(_c(x, y, r, m, 4) for x, y, r, m in ((-10, 230, 100, "#4E9A54"), (80, 205, 70, "#66B354"), (30, 300, 62, "#5DAE5B")))
        o += _gach(940, "#CDB9A4", "#BFA88F", "#8F7154") + _ghe(170, 985, 1.0, "#3E77B6") + _ghe(664, 990, 1.05); return o, _lg("a", "#F7CE66", "#F3BE55", "#E5A94A")
    if k == "nha":
        o = _r(0, 0, W, H, "url(#a)", 0, 0) + _c(600, 250, 62, "#FFF3C4", 0) + _p("M40 290 q34 -44 78 -14 q36 -48 84 -4 q48 -8 48 26 H40 Z", "#fff", 0) + _p("M430 230 q24 -30 54 -10 q26 -30 58 0 q30 0 30 18 H430 Z", "#fff", 0, them='opacity=".8"')
        o += _p("M0 700 Q120 640 240 690 T480 680 T720 690 V960 H0 Z", "#8CCB7A", 0) + _dua(56, 930, 1.0, 560, 40) + _dua(664, 930, .95, 600, -30)
        o += _r(130, 600, 470, 360, "#FCE8BF") + _r(130, 900, 470, 60, "#C98A62") + "".join(_r(x, 600, 22, 360, "#8A5A3C") for x in (130, 262, 446, 578)) + _r(300, 660, 130, 300, "#5F3F2C") + _r(300, 660, 56, 300, "#A87148") + _r(374, 660, 56, 300, "#A87148") + "".join(_p(f"M{x} {y} h28 v60 h-28 Z", "#8A5A3C", 3) for x in (314, 388) for y in (690, 780, 870)) + _cuaso(172, 690, 76, 110, "#F6DE9A") + _cuaso(486, 690, 76, 110, "#F6DE9A")
        o += _ngoi(84, 430, 562, 176, 76) + "".join(_r(x, 640, 26, 250, "#D93B3B", 4, 3.5) + "".join(_c(x + 13, y, 8, "#FFE36B", 0) for y in range(672, 880, 38)) for x in (270, 434)) + _r(312, 616, 106, 36, "#D93B3B", 4, 3.5) + _chu(365, 644, 27, "BÌNH AN", "#FFE36B")
        o += _chuoi(20, 965, .95) + _r(0, 948, W, H - 948, "#C9704E", 0, 0)
        for r_, y in enumerate((948, 984, 1030, 1090, 1168)): h_ = (36, 46, 60, 78, 112)[r_]; o += _p(f"M0 {y} H{W}", s="#A9553A", v=4) + "".join(_p(f"M{360+(q+(r_%2)*.5)*(74+r_*22)} {y} L{360+(q+(r_%2)*.5)*(82+r_*24)} {y+h_}", s="#A9553A", v=4) for q in range(-6, 7))
        o += _mai(648, 1000, .95) + _p("M66 1010 q-50 -76 -4 -118 h84 q46 42 -4 118 Z", "#A9764E", 5) + _c(104, 892, 46, "#6FB6D6", 5, 13) + _p("M52 940 q52 18 104 0", s="#7D5234", v=4); return o, _lg("a", "#7FCDF0", "#CDEFF5", "#FFF3D0")
    if k == "loto":
        o = _r(0, 0, W, H, "url(#a)", 0, 0) + "".join(_p(f"M360 640 L{360+1500*math.cos(q*.2618)} {640+1500*math.sin(q*.2618)} L{360+1500*math.cos(q*.2618+.13)} {640+1500*math.sin(q*.2618+.13)} Z", "#FFC23C", 0, them='opacity=".55"') for q in range(24)) + _c(360, 640, 290, "url(#g)", 0)
        for sx in (0, 1):
            g = "".join(_p(f"M{x} 180 H{x+40} Q{x+30} 560 {x+34-x*.25} 960 H{x-6-x*.25} Q{x-8} 560 {x} 180 Z", m, 3.5) for x, m in ((-10, "#C42E3C"), (28, "#E2483D"), (66, "#C42E3C"), (104, "#E2483D"))) + _r(-6, 660, 126, 20, "#FFD640", 8)
            o += g if not sx else f'<g transform="translate({W} 0) scale(-1 1)">{g}</g>'
        o += "".join(_p(f"M{x} 176 h92 v30 q-46 66 -92 0 Z", "#E2483D" if q % 2 else "#C42E3C") + _p(f"M{x+4} 212 q42 54 84 0", s="#FFD640", v=6) for q, x in enumerate(range(-10, 730, 90)))
        o += _r(0, 950, W, 330, "#A85B3A", 0, 0) + "".join(_p(f"M{360+q*70} 950 L{360+q*150} 1280", s="#8A4630", v=4) for q in range(-6, 7)) + _r(-10, 936, W + 20, 26, "#FFD640", 4, 5) + _r(-10, 1236, W + 20, 60, "#7D2A3A", 0, 5); return o, _lg("a", "#F58A2C", "#FFA733", "#F58A2C") + '<radialGradient id="g"><stop offset="0" stop-color="#FFFBE0"/><stop offset="1" stop-color="#FFFBE0" stop-opacity="0"/></radialGradient>'
    if k == "phong":
        o = _r(0, 0, W, 700, "#FCE3B4", 0, 0) + _r(0, 700, W, 250, "#8CCBB5", 0, 0) + _r(-6, 692, W + 12, 14, "#F7F0DF", 0, 4) + _r(-6, 926, W + 12, 24, "#C98F5C", 0, 4)
        o += _r(88, 268, 190, 230, "#3F8F86", 6, 5) + _r(100, 280, 166, 206, "#27336B", 3, 3) + _c(222, 324, 20, "#FFF1B5", 0) + "".join(_c(x, y, 3, "#fff", 0) for x, y in ((130, 310), (160, 352), (200, 400), (124, 430))) + _p("M100 486 V440 H128 V420 H160 V450 H196 V430 H232 V456 H266 V486 Z", "#1A2350", 0) + "".join(_p(f"M{x} 280 V486", s="#E8E0D0", v=6) for x in range(121, 262, 30)) + _r(78, 496, 210, 14, "#F2E6D2", 3)
        o += _r(330, 286, 96, 128, "#fff", 4, 4) + _r(330, 286, 96, 34, "#E2483D", 4, 4) + _chu(378, 311, 20, "THÁNG 12") + _chu(378, 384, 62, "22", "#E2483D") + _chu(378, 406, 14, "NHỚ ĐÓNG TIỀN NHÀ", "#4E3229")
        o += _r(452, 596, 236, 16, "#B87A48", 3, 4) + _cay(664, 596, .8) + _r(470, 536, 66, 60, "#F4F6F7", 14, 4) + _c(503, 534, 32, "#E2483D", 4, 9) + _r(548, 552, 22, 44, "#F2B233", 4, 3) + _r(576, 544, 22, 52, "#7CB342", 4, 3) + _r(604, 556, 22, 40, "#3E9ED0", 4, 3)
        o += _r(0, 950, W, 330, "#EAD9BE", 0, 0) + "".join(_p(f"M{360+a*70} 950 L{360+a*190} 1280", s="#CDB48C", v=4) for a in range(-6, 7)) + "".join(_p(f"M0 {y} H720", s="#CDB48C", v=4) for y in (984, 1036, 1110, 1200)) + "".join(_p(f"M{x} {y-9} l{16} 9 l-16 9 l-16 -9 Z", "#D9694A" if (x + y) % 2 else "#3F8F86", 0) for x, y in ((110, 1010), (243, 1011), (360, 1010), (477, 1011), (610, 1010), (60, 1073), (210, 1072), (360, 1073), (510, 1072), (660, 1073), (120, 1155), (360, 1155), (600, 1155)))
        return o, ""
    if k == "vanphong":
        o = _r(0, 0, W, 950, "#D9ECEA", 0, 0) + "".join(_r(x, 0, 60, 950, "#CFE4E2", 0, 0) for x in range(30, W, 120)) + _r(0, 900, W, 50, "#8AA9A8", 0, 4)
        o += _r(64, 250, 250, 180, "#5B7F95", 6, 6) + _r(76, 262, 226, 156, "#A9D8EA", 3, 3) + _p("M76 418 V350 H112 V320 H146 V366 H180 V300 H214 V346 H250 V330 H302 V418 Z", "#7FA9BE", 0) + "".join(_p(f"M76 {y} H302", s="#F3F7F7", v=7) for y in range(274, 340, 15)) + _p("M189 262 V418", v=4)
        o += _r(352, 250, 250, 60, "#E2483D", 10, 5) + _chu(477, 293, 36, "CÔNG TY MÍT") + _r(362, 330, 104, 78, "#FFF6DC", 4, 6) + _chu(414, 364, 17, "BẰNG KHEN", "#C0392B") + _chu(414, 390, 14, "SẾP KHÓ TÍNH", "#4E3229") + _p("M370 338 h88 v62 h-88 Z", s="#D9A441", v=3)
        o += _r(20, 560, 150, 390, "#8FA3B0", 6, 5) + "".join(_r(32, y, 126, 84, "#A9BBC6", 4, 4) + _r(76, y + 34, 38, 12, "#5F717D", 5, 3) for y in (574, 668, 762, 856)) + _cay(66, 560, .8) + _r(98, 520, 50, 40, "#F2B233", 3, 4)
        o += _r(584, 690, 92, 260, "#F4F7F8", 10, 5) + _r(600, 770, 60, 46, "#CBD8DD", 6, 3) + _c(618, 762, 6, "#3E9ED0", 2) + _c(642, 762, 6, "#E2483D", 2) + _r(596, 580, 68, 112, "#9AD4F0", 20, 5) + _p("M608 604 V670", s="#fff", v=6)
        o += _r(0, 950, W, 330, "#B9A48A", 0, 0) + "".join(_p(f"M{360+a*90} 950 L{360+a*230} 1280", s="#A48E73", v=4) for a in range(-5, 6)) + "".join(_p(f"M0 {y} H720", s="#A48E73", v=4) for y in (990, 1060, 1160))
        return o, ""
    if k == "dalat":
        th = lambda x, y, s, m: _r(x - 7 * s, y - 40 * s, 14 * s, 44 * s, "#7A5236", 2, 3) + "".join(_p(f"M{x} {y-(210-q*46)*s} L{x+(34+q*16)*s} {y-(130-q*46)*s} H{x-(34+q*16)*s} Z", m, 4) for q in (2, 1, 0))
        o = _r(0, 0, W, 950, "url(#dl)", 0, 0) + _p("M-10 620 Q120 480 260 590 Q420 440 560 570 Q660 510 740 580 V960 H-10 Z", "#9CC3B4", 0) + _p("M-10 720 Q160 600 340 700 Q540 590 740 700 V960 H-10 Z", "#74A98F", 4)
        o += "".join(th(x, y, s, m) for x, y, s, m in ((90, 800, 1.0, "#4F8F70"), (212, 760, .8, "#5C9C7C"), (640, 790, 1.05, "#4F8F70"), (520, 750, .75, "#5C9C7C")))
        o += _r(300, 700, 150, 130, "#B97A4B", 4, 5) + _p("M280 706 L375 620 L470 706 Z", "#A8443A", 5) + _r(354, 760, 42, 70, "#6E4630", 3, 4) + _r(314, 730, 30, 32, "#FFE7A0", 3, 3) + _r(408, 730, 30, 32, "#FFE7A0", 3, 3) + _p("M-10 840 Q200 790 380 830 Q560 790 740 840 V960 H-10 Z", "#8DBE74", 4)
        o += "".join(_c(x + a * 13, y + b * 10, 13, m, 2) for x, y, m in ((50, 890, "#8FA8F0"), (130, 910, "#C79BEA"), (590, 895, "#8FA8F0"), (676, 905, "#E9A3D0")) for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1), (0, 0))) + _r(0, 940, W, 340, "#A9C98A", 0, 4) + _r(460, 846, 116, 44, "#F2D9A0", 4, 4) + _chu(518, 878, 28, "ĐÀ LẠT", "#4E3229") + _r(512, 890, 12, 50, "#7A5236", 2, 3)
        return o, _lg("dl", "#BFD9EA", "#EAF2F0")
    if k == "coxua":
        binh = lambda x, y, s, m, h: _p(f"M{x-14*s} {y-112*s} H{x+14*s} L{x+10*s} {y-88*s} Q{x+46*s} {y-66*s} {x+36*s} {y-30*s} Q{x+30*s} {y-8*s} {x+20*s} {y} H{x-20*s} Q{x-30*s} {y-8*s} {x-36*s} {y-30*s} Q{x-46*s} {y-66*s} {x-10*s} {y-88*s} Z", m, 4) + _p(f"M{x-34*s} {y-52*s} q{11*s} {-16*s} {22*s} 0 t{22*s} 0 t{22*s} 0", s=h, v=5)
        o = _r(0, 0, W, 950, "#2F6F62", 0, 0) + "".join(_p(f"M{x} {y} l18 24 l-18 24 l-18 -24 Z", "#3B7F71", 0) for x in range(20, W, 76) for y in range(200, 900, 96)) + _r(0, 880, W, 70, "#7A4A2E", 0, 4)
        for x in (52, 496):
            o += _r(x, 420, 172, 500, "#8A5532", 8, 6) + "".join(_r(x + 14, y, 144, 138, "#F2D9A8", 4, 4) for y in (436, 594, 752)) + _p(f"M{x-12} 420 H{x+184} L{x+168} 388 H{x+4} Z", "#A86A3E", 5)
        o += binh(102, 570, 1.0, "#E9F1F7", "#3E6FB6") + binh(176, 570, .72, "#C9694A", "#FFE1A0") + binh(136, 728, 1.05, "#7DB7A0", "#F4FFF6") + binh(108, 886, .8, "#F2B233", "#A8443A") + binh(178, 886, .95, "#E9F1F7", "#3E6FB6") + binh(546, 570, .85, "#F2B233", "#A8443A") + binh(616, 570, 1.0, "#E9F1F7", "#3E6FB6") + binh(582, 728, 1.05, "#C9694A", "#FFE1A0") + binh(544, 886, .95, "#7DB7A0", "#F4FFF6") + binh(618, 886, .75, "#E9F1F7", "#3E6FB6")
        o += _r(214, 250, 292, 74, "#B8342F", 12, 6) + _r(224, 260, 272, 54, "none", 8, 3, 'style="stroke:#FFD640"') + _chu(360, 300, 33, "ĐỊNH GIÁ CỔ VẬT", "#FFE36B") + "".join(_r(x, 360, 46, 340, "#D93B3B", 4, 4) + "".join(_chu(x + 23, 402 + q * 62, 32, c, "#FFE36B") for q, c in enumerate(s_)) for x, s_ in ((252, ("CÀNG", "CŨ", "CÀNG", "QUÝ")), (424, ("CÀNG", "CÃI", "CÀNG", "LÌ")))).replace('font-size="32"', 'font-size="17"')
        o += _r(0, 950, W, 330, "#B5533F", 0, 0) + "".join(_p(f"M{360+a*96} 950 L{360+a*240} 1280", s="#9A4231", v=4) for a in range(-5, 6)) + _p("M130 950 L20 1280 H700 L590 950 Z", "#D9A441", 4) + _p("M156 950 L60 1280 H660 L564 950 Z", "#C2453A", 3); return o, ""
    if k == "xedo":
        o = _r(0, 0, W, H, "#F3E2BE", 0, 0) + _r(0, 200, W, 50, "#D8B988", 0, 4) + "".join(_r(x, 318, 300, 260, "#9FD8EE", 26, 8) for x in (42, 378))
        o += _r(0, 600, W, 60, "#3E8E86", 0, 4) + _r(0, 660, W, 300, "#E7CF9F", 0, 0) + "".join(_r(x, 640, 200, 320, "#C8503F", 34, 6) + _r(x + 20, 660, 160, 72, "#FFF3E0", 18, 4) + "".join(_p(f"M{x+q} 750 V950", s="#A53D30", v=5) for q in (66, 134)) for x in (20, 260, 500)) + _r(0, 950, W, 330, "#8C8F94", 0, 0) + "".join(_p(f"M0 {y} H{W}", s="#777A80", v=5) for y in (985, 1040, 1110, 1190))
        o += "".join(_p(f"M{x} 300 q26 130 -8 290 h{s*-1*0+64} q34 -150 0 -290 Z", "#F2A33C", 5) + "".join(_p(f"M{x+q} 306 q22 130 -6 276", s="#D07F22", v=4) for q in (18, 38)) for x, s in ((34, 1), (330, 1), (636, 1))) + _r(0, 290, W, 18, "#A9825A", 4, 4); return o, ""
    if k == "hutieu":
        o = _r(0, 0, W, 950, "#BFE0CF", 0, 0) + "".join(_r(x + (y // 46 % 2) * 23 - 23, y, 44, 44, "#D3ECDF", 2, 2) for x in range(0, W + 46, 46) for y in range(660, 950, 46)) + _r(0, 646, W, 14, "#3F8F86", 0, 3)
        o += _r(60, 252, 296, 78, "#D93B3B", 12, 6) + _chu(208, 306, 44, "HỦ TIẾU DÌ TƯ", "#FFE36B").replace('font-size="44"', 'font-size="37"') + _r(410, 262, 196, 214, "#FFF8E8", 8, 5) + "".join(_chu(508, 304 + q * 42, 26, s_, m) for q, (s_, m) in enumerate((("Tô nhỏ: 35", "#4E3229"), ("Tô lớn: 45", "#4E3229"), ("Thêm vua:", "#C0392B"), ("hết rồi", "#C0392B"))))
        o += _r(54, 420, 270, 330, "#8FB7C4", 10, 6) + _r(66, 432, 246, 178, "#E8F7FA", 4, 4) + "".join(_p(f"M{x} 436 v34", s="#8D8278", v=5) + _p(f"M{x-20} 470 q20 -14 40 0 l-4 80 q-16 20 -32 0 Z", m, 4) for x, m in ((104, "#C9694A"), (160, "#D98A5C"), (216, "#C9694A"), (270, "#E0A070"))) + _r(66, 620, 246, 118, "#F2D9A8", 4, 4) + _chu(189, 694, 38, "HỦ TIẾU", "#C0392B") + _r(40, 744, 300, 206, "#B9824F", 6, 5)
        o += _p("M430 620 H640 L622 800 H448 Z", "#C7CED3", 6) + _c(535, 620, 105, "#E9A95C", 6, 24) + _r(414, 796, 244, 154, "#A9634A", 8, 5) + _p("M500 850 q34 -60 68 0 q20 60 -34 70 q-54 -10 -34 -70 Z", "#FFB23C", 4) + _cay(676, 950, 1.0)
        o += _gach(950, "#E7D3B4", "#D3B88F", "#8F7154"); return o, ""
    if k == "song":
        o = _r(0, 0, W, H, "url(#a)", 0, 0) + _c(170, 480, 80, "#FFF3C4", 0) + _p("M0 640 Q100 570 220 620 T460 600 T720 620 V720 H0 Z", "#6FB56C", 4) + "".join(_dua(x, 690, .5, 460, n) for x, n in ((70, 50), (520, -40), (610, 40), (690, -50))) + _r(0, 690, W, 590, "url(#b)", 0, 0) + _p("M0 690 H720", v=5)
        o += "".join(_p(f"M{x} 700 Q{x+a} {620} {x+a*2.2} {580} Q{x+a*1.2} {650} {x+12} 700 Z", "#4E9A54", 3) for x in (6, 40, 670, 700) for a in (-24, -6, 14, 30)); return o, _lg("a", "#FFB27A", "#FFE0A8") + _lg("b", "#8CCFC8", "#4F9DA8")
    sys.exit(f"Không có nền '{k}'. Xem danh sách đầu file nen_viet.py.")
def _manh(ten, ve, w, h):                 # mảnh cử động, vẽ một lần rồi dán nhiều chỗ
    if ten not in _nv: _nv[ten] = _svg(ve(), w, h)
    return _nv[ten]
def _xe():                                # người đi xe máy đội nón bảo hiểm, chở cây mai
    return _c(48, 150, 32, "#4A4545", 5) + _c(48, 150, 13, "#D9D2C6", 3) + _c(200, 150, 32, "#4A4545", 5) + _c(200, 150, 13, "#D9D2C6", 3) + _p("M40 128 Q60 96 118 102 L150 116 L176 80 L196 84 L206 128 L172 146 H92 Q70 124 40 128 Z", "#3E9ED0", 5) + _p("M172 70 L198 66", v=7) + _p("M84 100 Q82 44 116 40 Q142 46 134 74 L172 78 L168 90 L122 92 L142 116 L134 142 L118 140 L120 118 L90 112 Z", "#F08A3C", 4.5) + _c(122, 28, 22, "#F2C49A", 4) + _p("M98 28 Q98 -2 124 2 Q148 6 146 26 Z", "#E2483D", 4.5) + _r(30, 62, 48, 38, "#8A5A3C", 5) + _p("M54 62 V20 M54 40 l-20 -18 M54 34 l20 -16", s="#7A5136", v=5) + "".join(_c(a, b, 7, "#FFD42E", 2) for a, b in ((34, 20), (54, 14), (74, 16), (44, 34), (64, 30)))
def _ga():                                # gà
    return _p("M20 60 Q0 30 16 14 Q30 40 50 40 Q66 38 70 16 Q88 8 92 26 L104 32 L92 38 Q96 76 60 80 Q30 82 20 60 Z", "#D9803C", 4) + _p("M72 16 q2 -14 9 -6 q6 -10 11 4 Z", "#E2483D", 3) + _c(83, 24, 3, _IN, 0) + _p("M50 80 V96 M64 80 V96", v=4) + _p("M36 56 q16 14 30 0", s="#A5552A", v=4)
def _ao(m, m2):                           # đồ phơi
    return _p("M14 6 L30 2 Q40 12 50 2 L66 6 L78 30 L64 38 L60 30 V84 H20 V30 L16 38 L2 30 Z", m, 4) + _p("M20 52 H60", s=m2, v=7)
def _ghe_thuyen():
    return _p("M4 60 Q120 96 236 50 L212 108 Q120 122 36 104 Z", "#A5623C", 5) + _p("M70 66 Q74 20 124 20 Q172 20 176 62 Z", "#E9C98A", 5) + "".join(_c(x, 60, 11, "#F08A3C", 3) for x in (40, 58, 192, 208)) + _p("M206 56 V4", s="#7A5136", v=5) + _c(206, 12, 11, "#8CBF4A", 3)
def _bay(im, L, x, y, rot=0):
    dan(im, L.rotate(rot, resample=Image.BICUBIC, expand=True) if rot else L, int(x), int(y))
def _co(d, y, t, i=0, vong=46):           # cờ dây tam giác bay phất phơ
    P = [(x, y + vong * math.sin(math.pi * x / W) + 3 * math.sin(t * 3 + x * .02)) for x in range(-10, W + 40, 40)]; d.line(P, fill=(78, 50, 41), width=3)
    for k, (x, yy) in enumerate(P[:-1]): s = 7 * math.sin(t * 5 + k * .9); d.polygon([(x + 4, yy + 2), (x + 34, yy + 3), (x + 19 + s, yy + 36)], fill=((226, 72, 61), (255, 214, 64), (67, 163, 94), (62, 158, 208))[(k + i) % 4], outline=(78, 50, 41))
def _den(d, y, t, vong=40, n=13):         # đèn dây nhấp nháy
    f = lambda x: y + vong * math.sin(math.pi * x / W); d.line([(x, f(x)) for x in range(0, W + 20, 20)], fill=(78, 50, 41), width=3)
    for k in range(n): x = (k + .5) * W / n; s = (int(t * 4) + k) % 3 == 0; r = 11 if s else 9; d.ellipse((x - r, f(x) + 2, x + r, f(x) + 2 + 2 * r), fill=(255, 250, 200) if s else (255, 196, 70), outline=(78, 50, 41), width=3)
def trai_nen(im, a, dat=945, p=1.4):
    """Trải ảnh nền 720x1280 lên khung(): bớt trời, giữ mặt đất đúng chỗ, kéo dài phần sàn xuống dưới thẻ sản phẩm."""
    w = KW / p; x0 = (W - w) / 2; yd = 950 + OY; tren = yd / p
    im.paste(a.resize((KW, yd), Image.BILINEAR, box=(x0, dat - tren, x0 + w, dat)), (0, 0)); im.paste(a.resize((KW, KH - yd), Image.BILINEAR, box=(x0, dat, x0 + w, H)), (0, yd))
def nen(im, k, t=0.0, mo=.14):
    """Dán nền loại k lên im, có vật cử động theo t."""
    if im.size == (KW, KH):               # khung lớn: phóng nền cho tràn hết giấy, mặt đất vẫn ở y khoảng 950 của cảnh
        a = _nv.setdefault("_tam", Image.new("RGBA", (W, H))); nen(a, k, t, mo); trai_nen(im, a); return im
    kk = (k, mo)
    if kk not in _nv:
        b, df = _tinh(k); a = _svg(b, defs=df).convert("RGB"); _nv[kk] = Image.blend(a, Image.new("RGB", (W, H), (255, 246, 226)), mo)
    im.paste(_nv[kk], (0, 0)); d = ImageDraw.Draw(im)
    if k == "hem":
        d.line((222, 640, 520, 622), fill=(78, 50, 41), width=3)
        for q, (m, m2) in enumerate((("#F48FB1", "#fff"), ("#FFF3E0", "#3E9ED0"), ("#9CCC65", "#FFE36B"))): _bay(im, _manh(f"ao{q}", lambda: _ao(m, m2), 80, 90), 240 + q * 70, 636 - q * 4, 6 * math.sin(t * 2.4 + q * .8))
        p = (t * .22 + .1) % 1.0; xe = _manh("xe", _xe, 236, 186); x = W + 60 - p * 1.0 * (W + 420); _bay(im, xe.transpose(Image.FLIP_LEFT_RIGHT), x, 800 + 3 * math.sin(t * 20)); d = ImageDraw.Draw(im)
        for q in range(3): u = (t * 2 + q / 3) % 1; r = 7 + 13 * u; X = x + 236 + 50 * u; d.ellipse((X - r, 950 - r - 12 * u, X + r, 950 + r - 12 * u), fill=(226, 218, 208))
    elif k == "cho":
        _den(d, 226, t, vong=30)
        for q in range(2):   # khách đi chợ, chỉ thấy nón lá nhấp nhô phía sau
            x = (t * (46 + 22 * q) + q * 420) % (W + 200) - 100; x = x if q else W - x; y = 836 - 5 * abs(math.sin(t * 6 + q))
            if 265 < x < 460: d.rounded_rectangle((x - 34, y + 26, x + 34, 948), 26, fill=((240, 170, 90), (120, 170, 220))[q], outline=(78, 50, 41), width=4); d.ellipse((x - 21, y - 6, x + 21, y + 34), fill=(242, 196, 154), outline=(78, 50, 41), width=4); d.polygon([(x - 48, y + 8), (x, y - 34), (x + 48, y + 8)], fill=(246, 226, 168), outline=(78, 50, 41), width=4)
    elif k == "caphe":
        _den(d, 212, t, 26, 11)
        for q in range(3): u = (t * .22 + q / 3) % 1; X = 40 + 520 * u + 40 * math.sin(t * 1.6 + q * 2); Y = 260 + 720 * u; a = t * 2.4 + q; d.polygon([(X + 17 * math.cos(a), Y + 17 * math.sin(a)), (X + 8 * math.cos(a + 1.6), Y + 8 * math.sin(a + 1.6)), (X - 17 * math.cos(a), Y - 17 * math.sin(a)), (X + 8 * math.cos(a - 1.6), Y + 8 * math.sin(a - 1.6))], fill=(214, 120, 50), outline=(78, 50, 41))
        for q in range(4): u = (t * .5 + q / 4) % 1; X = 646 + 10 * math.sin(t * 3 + q); r = 6 + 9 * u; Y = 420 - 80 * u; d.ellipse((X - r, Y - r, X + r, Y + r), outline=(255, 250, 238), width=4)
    elif k == "nha":
        _co(d, 250, t, vong=54); g = _manh("ga", _ga, 110, 100); p = (t * .11) % 2; tr = p < 1; x = 150 + 300 * (p if tr else 2 - p); mo_ = math.sin(t * 5) > .3
        _bay(im, g if tr else g.transpose(Image.FLIP_LEFT_RIGHT), x, 872 + 4 * abs(math.sin(t * 9)), (-14 if tr else 14) if mo_ else 0); d = ImageDraw.Draw(im)
        for q in range(6): u = (t * .16 + q / 6) % 1; X = 560 + (q * 53) % 150 - 90 * u + 16 * math.sin(t * 2 + q); Y = 680 + 330 * u; d.ellipse((X - 7, Y - 5, X + 7, Y + 5), fill=(255, 212, 46), outline=(200, 130, 30))
    elif k == "loto":
        for q in range(19): s = (q + int(t * 6)) % 3 == 0; x = q * 40; r = 12 if s else 10; d.ellipse((x - r, 949 - r, x + r, 949 + r), fill=(255, 252, 214) if s else (226, 72, 61), outline=(78, 50, 41), width=3)
        for sx in (-1, 1):   # đèn rọi
            a = .32 * math.sin(t * 1.6 + sx); L = Image.new("RGBA", (W // 4, H // 4), (0, 0, 0, 0)); X = 360 + sx * 300; ImageDraw.Draw(L).polygon([(X / 4, 50), ((360 - sx * 60 + 500 * a - 130) / 4, 250), ((360 - sx * 60 + 500 * a + 130) / 4, 250)], fill=(255, 255, 220, 62)); im.alpha_composite(L.resize((W, H), Image.BILINEAR))
        rd = random.Random(2)
        for q in range(16): u = (t * (.16 + .1 * rd.random()) + rd.random()) % 1; X = rd.random() * W + 24 * math.sin(t * 2 + q); Y = 230 + 720 * u; s = abs(math.cos(t * 5 + q)) * 8 + 2; d.rectangle((X - s, Y - 7, X + s, Y + 7), fill=((226, 72, 61), (62, 158, 208), (67, 163, 94), (255, 255, 255))[q % 4])
    elif k == "phong":
        x, y = 560, 372; d.line((x, y, x, y + 86), fill=(78, 50, 41), width=16); d.line((x, y, x, y + 86), fill=(240, 240, 236), width=8); d.ellipse((x - 62, y - 62, x + 62, y + 62), fill=(226, 240, 240), outline=(78, 50, 41), width=5)
        for q in range(3): a = t * 21 + q * 2.094; d.ellipse((x + 26 * math.cos(a) - 21, y + 26 * math.sin(a) - 21, x + 26 * math.cos(a) + 21, y + 26 * math.sin(a) + 21), fill=(98, 176, 206))
        for q in range(8): a = q * .785; d.line((x + 12 * math.cos(a), y + 12 * math.sin(a), x + 60 * math.cos(a), y + 60 * math.sin(a)), fill=(120, 130, 134), width=2)
        d.ellipse((x - 13, y - 13, x + 13, y + 13), fill=(226, 72, 61), outline=(78, 50, 41), width=4)
        u = (t * .13) % 1; X = 300 + 330 * u; Y = 560 + 5 * math.sin(t * 16)   # thằn lằn bò trên tường
        d.line((X - 34, Y + 6 * math.sin(t * 16), X, Y), fill=(150, 116, 84), width=6); d.ellipse((X - 6, Y - 7, X + 26, Y + 7), fill=(176, 140, 102), outline=(78, 50, 41), width=2); d.ellipse((X + 20, Y - 7, X + 38, Y + 7), fill=(176, 140, 102), outline=(78, 50, 41), width=2)
        for a in (0, 18): d.line((X + a, Y - 12 + 4 * math.sin(t * 16 + a), X + a, Y + 12 + 4 * math.sin(t * 16 + a)), fill=(120, 90, 64), width=3)
    elif k == "vanphong":
        x, y = 640, 372; d.ellipse((x - 42, y - 42, x + 42, y + 42), fill=(255, 255, 255), outline=(78, 50, 41), width=6); a = t * 1.05; d.line((x, y, x + 27 * math.sin(a), y - 27 * math.cos(a)), fill=(226, 72, 61), width=4); d.line((x, y, x + 18 * math.sin(a / 12 + 3), y - 18 * math.cos(a / 12 + 3)), fill=(78, 50, 41), width=6)
        x, y = 128, 500; b = 12 * math.sin(t * 6); d.ellipse((x - 24, y - 18, x + 24, y + 24), fill=(255, 214, 92), outline=(78, 50, 41), width=4); [d.polygon([(x + s * 8, y - 14), (x + s * 21, y - 30), (x + s * 23, y - 6)], fill=(255, 214, 92), outline=(78, 50, 41)) for s in (-1, 1)]; [d.arc((x + s * 10 - 5, y - 4, x + s * 10 + 5, y + 6), 200, 340, fill=(78, 50, 41), width=3) for s in (-1, 1)]; d.line((x + 24, y + 10, x + 36, y - 14 + b), fill=(78, 50, 41), width=13); d.line((x + 24, y + 10, x + 36, y - 14 + b), fill=(255, 214, 92), width=7)
        for q in range(3): u = (t * .5 + q / 3) % 1; r = 4 + 3 * q % 3; d.ellipse((630 - r + 8 * math.sin(t * 3 + q), 684 - 80 * u - r, 630 + r + 8 * math.sin(t * 3 + q), 684 - 80 * u + r), outline=(255, 255, 255), width=3)
    elif k == "dalat":
        L = Image.new("RGBA", (W // 4, H // 4), (0, 0, 0, 0)); e = ImageDraw.Draw(L)
        for q in range(9): x = ((q * 47 + t * (7 + q % 3 * 4)) % 260) - 40; y = 118 + (q * 37) % 100; e.ellipse((x - 44, y - 11, x + 44, y + 13), fill=(255, 255, 255, 105))
        im.alpha_composite(L.resize((W, H), Image.BILINEAR))
    elif k == "xedo":                     # cảnh ngoài cửa sổ chạy ngang, xe lắc nhẹ
        for x0 in (50, 386):
            L = Image.new("RGB", (284, 244), (159, 216, 238)); e = ImageDraw.Draw(L); e.rectangle((0, 168, 284, 244), fill=(142, 198, 112)); e.rectangle((0, 214, 284, 244), fill=(150, 150, 156))
            for q in range(5):
                x = (q * 130 - t * 210 + x0) % 650 - 160; e.rectangle((x + 34, 96, x + 44, 176), fill=(122, 82, 54)); e.ellipse((x, 40, x + 80, 116), fill=(78, 154, 84), outline=(78, 50, 41), width=4)
            for q in range(3): x = (q * 217 - t * 120 + x0) % 650 - 200; e.rectangle((x, 116, x + 92, 176), fill=(255, 231, 189), outline=(78, 50, 41), width=4); e.polygon([(x - 12, 118), (x + 46, 78), (x + 104, 118)], fill=(201, 98, 63), outline=(78, 50, 41))
            m = Image.new("L", L.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 283, 243), 20, fill=255); im.paste(L, (x0, 326), m)
        for x in (34, 330, 636): b = 7 * math.sin(t * 5 + x); ImageDraw.Draw(im).polygon([(x, 302), (x + 62, 302), (x + 66 + b, 450), (x + 54 + b, 588), (x - 8 + b, 588), (x + 14 + b, 450)], fill=(242, 163, 60), outline=(78, 50, 41), width=5)
        d = ImageDraw.Draw(im)
        for q in range(5): x = 70 + q * 146; g = 12 * math.sin(t * 4 + q * .3); d.line((x, 250, x + g, 288), fill=(78, 50, 41), width=5); d.ellipse((x + g - 17, 284, x + g + 17, 318), outline=(78, 50, 41), width=8)
    elif k == "hutieu":
        for q in range(7): u = (t * .42 + q / 7) % 1; X = 470 + (q * 41) % 140 + 14 * math.sin(t * 2.4 + q); r = 10 + 26 * u; Y = 606 - 210 * u; d.ellipse((X - r, Y - r, X + r, Y + r), outline=(255, 255, 255), width=6)
        for q in range(3): h = 10 * math.sin(t * 13 + q * 2); X = 512 + q * 24; d.polygon([(X - 12, 926), (X, 868 + h), (X + 12, 926)], fill=(255, 226, 107), outline=(226, 100, 40))
    elif k == "coxua":
        for sx in (150, 572):
            g = 9 * math.sin(t * 2 + sx); d.line((sx, 200, sx + g, 262), fill=(78, 50, 41), width=4); d.ellipse((sx + g - 40, 258, sx + g + 40, 336), fill=(230, 60, 52), outline=(78, 50, 41), width=5); d.arc((sx + g - 18, 258, sx + g + 18, 336), 90, 270, fill=(255, 150, 90), width=4); d.rectangle((sx + g - 18, 250, sx + g + 18, 262), fill=(255, 214, 64), outline=(78, 50, 41), width=3); d.line((sx + g, 336, sx + g * 1.6, 376), fill=(255, 214, 64), width=7)
    elif k == "song":
        _bay(im, _manh("ghe", _ghe_thuyen, 240, 124), (t * 28 + 60) % (W + 300) - 260, 640 + 4 * math.sin(t * 2))
        for q in range(16): x = (q * 97 + 26 * math.sin(t + q)) % W; y = 780 + q * 30; d.arc((x, y, x + 90, y + 18), 190, 350, fill=(224, 244, 242), width=5)
    return im
