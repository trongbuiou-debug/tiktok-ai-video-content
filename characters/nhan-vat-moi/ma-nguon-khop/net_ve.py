"""Nét vẽ vector: mắt, chân mày, miệng, bàn tay, cổ tay áo. Mỗi hàm trả chuỗi svg."""
import math
AO = {"G": ("#fba6ae", "#d8808f", "#2a1214"), "T": ("#6bc4bd", "#52939b", "#0f1c20")}
DA = {"G": ("#fedcc4", "#e3b09a"), "T": ("#fccfaa", "#e0a285")}
I = "#23120f"
def net(d, w=3.2, c=I): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def to(d, f, w=0, c=I): return f'<path d="{d}" fill="{f}"' + (f' stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>' if w else "/>")

def _mat_G(ben, kieu, nx, ny):
    # ben 0: mắt bên trái ảnh. ben 1: soi gương, nhỏ hơn chút vì mặt hơi quay
    T = "" if ben == 0 else "translate(331 472) scale(-.84 .84) translate(-223 -464)"
    s = -1 if ben else 1
    if kieu in ("mo", "to"):
        ir = .72 if kieu == "to" else 1
        cx, cy = 240.5 - (9 if ben else 0) * 1 + s * nx * 5 - (8 if kieu == "to" else 0), 474.5 + ny * 5 - (8 if kieu == "to" else 0)
        if ben: cx = 223 - (cx - 223) + 8
        tr = "M197 482 C194 460 204 441 226 441 C245 441 254 458 254 474 C254 482 252 486 249 487.5 Q225 482 203 486Z"
        o = f'<clipPath id="m{ben}"><path d="{tr}"/></clipPath>' + to(tr, "#fff")
        o += f'<g clip-path="url(#m{ben})">' + net("M195 484 C192 458 204 443 226 443 C245 443 253 457 256 470", 9, "#dcd3da")
        o += f'<ellipse cx="{cx}" cy="{cy}" rx="{11.8*ir}" ry="{14.6*ir}" fill="#231514"/>'
        if ir == 1: o += to(f"M{cx-8} {cy+1} Q{cx-5} {cy+7} {cx} {cy+7} Q{cx+5} {cy+7} {cx+7} {cy+1} Q{cx+9} {cy+13} {cx} {cy+13.5} Q{cx-9} {cy+12} {cx-8} {cy+1}Z", "#5e4a44")
        o += f'<circle cx="{cx-4*s*ir}" cy="{cy-7*ir}" r="{3.8*ir}" fill="#fff"/></g>'
        o += to("M197 482 C188.5 473 190 460 194 454 C200 443 212 437.8 226 437.8 C242 437.8 250 450 253 462 C247 452 240 443.6 226 443.6 C211 443.6 203 451 199.5 460 C195.5 469 196 476 197 482Z", I)
        o += to("M201.5 449 Q197 448.5 194.5 443.5 Q195 451 199 453.5Z M194 457.5 Q188 458 184.3 455.5 Q188 461.5 193 462.5Z", I)
        o += net("M203 485.8 Q225 482 246 490", 1.7)
    elif kieu == "cuoi":       # mắt cong như bên nháy mắt của ảnh gốc
        o = to("M197 477 Q202 459 224 458.5 Q243 459 251 477 Q250 480 247 477.5 Q240 466 224 465.5 Q209 466 200 478.5 Q197 480 197 477Z M201 466 Q194 465 191 460 Q192 469 199 470Z M198 472 Q190 473 186 469 Q189 477 197 476Z", I)
    elif kieu == "nham":
        o = to("M196 470 Q223 487 252 471 Q252 474 249 477 Q224 491 199 477 Q196 474 196 470Z M203 478 Q198 482 193 482 Q199 486 206 481Z M199 474 Q193 476 188 474.5 Q193 480 201 477.5Z", I)
    elif kieu == "nua":
        cx = 232 + nx * 5
        tr = "M199 465 L252 465 C253 481 247 487 225 487 C205 487 199 480 199 465Z"
        o = f'<clipPath id="n{ben}"><path d="{tr}"/></clipPath>' + to(tr, "#fff") + f'<g clip-path="url(#n{ben})"><ellipse cx="{cx}" cy="470" rx="10.5" ry="12.5" fill="#231514"/><circle cx="{cx-4*s}" cy="471" r="2.6" fill="#fff"/></g>'
        o += to("M193 463 Q224 458 254 463.5 Q256 467 253 469 Q224 465 196 469.5 Q191 467 193 463Z M196 464 Q190 463 186 459.5 Q188 467 194 468.5Z", I) + net("M203 486 Q225 490 246 485", 1.7)
    elif kieu == "tim":
        o = f'<path d="M225 487 C199 470 199 450 212 448 C220 447 224 453 225 457 C226 453 230 447 238 448 C251 450 251 470 225 487Z" fill="#ef5168" stroke="{I}" stroke-width="3.2" stroke-linejoin="round"/>' + net("M209 458 Q210 453 214 453", 2.6, "#ffc3cb")
    return f'<g transform="{T}">{o}</g>'

MAY_G = {"cao": ("M214 412 Q233 401 251 415", "M319 424 Q333 415 351 428"), "gian": ("M216 407 Q234 411 252 425", "M311 430 Q326 420 347 418"),
         "buon": ("M214 420 Q229 416 248 404", "M318 413 Q331 424 350 430"), "thuong": ("M214 416 Q234 404 251 418", "M319 425 Q333 418 351 432")}
def _may(d, w=4.6): return net(d, w, "#1f1514")

def _mat_T(ben, kieu, nx, ny):
    x, y, w = ((576, 440, 27), (684, 427, 32))[ben]; f = -4 if ben == 0 else -5; o = ""
    if kieu in ("mo", "to"):
        h, r = (17, 9.5) if kieu == "mo" else (21, 6.5)
        o = f'<ellipse cx="0" cy="0" rx="{w-2}" ry="{h}" fill="#fff" stroke="{I}" stroke-width="2.8"/><circle cx="{4+nx*8}" cy="{ny*5}" r="{r}" fill="#231a16"/><circle cx="{1+nx*8}" cy="{ny*5-3.5}" r="2.6" fill="#fff"/>'
        o += net(f"M{-w+1} -5 C{-w+8} {-h-3} {w-8} {-h-3} {w-1} -5", 5.4)
    elif kieu == "nua":     # đúng kiểu lim dim của ảnh gốc, con ngươi liếc được
        tr = f"M{-w+1} -5 H{w-1} C{w-3} 9 {w*.45} 15 0 15 C{-w*.45} 15 {-w+3} 9 {-w+1} -5Z"; cx = 5 + nx * 9
        o = f'<clipPath id="t{ben}"><path d="{tr}"/></clipPath>' + to(tr, "#fff") + f'<g clip-path="url(#t{ben})"><path d="M{-w} -3 H{w}" stroke="#ddd3d6" stroke-width="5"/><circle cx="{cx}" cy="-3" r="9" fill="#231a16"/></g>'
        o += net(f"M{-w+3} 7 Q{-w*.4} 15.5 0 15.5 Q{w*.5} 15 {w-3} 6", 2.6) + net(f"M{-w+1} -5 H{w-1}", 5.2)
    elif kieu == "nham": o = net(f"M{-w+2} -1 Q0 9 {w-2} -1", 5) 
    elif kieu == "cuoi": o = net(f"M{-w+3} 6 Q0 -17 {w-3} 6", 5.4)
    elif kieu == "tim": o = f'<path d="M0 21 C-27 4 -26 -17 -12 -18 C-4 -19 -1 -13 0 -9 C1 -13 4 -19 12 -18 C26 -17 27 4 0 21Z" fill="#ef5168" stroke="{I}" stroke-width="3.2" stroke-linejoin="round"/>' + net("M-16 -7 Q-15 -12 -11 -12", 2.6, "#ffc3cb")
    return f'<g transform="translate({x} {y}) rotate({f})">{o}</g>'

def _day(d, w=9.5):       # chân mày cậu trai: nét dày, thuôn hai đầu
    (x0, y0), (cx, cy), (x1, y1) = d; n = 26; tr = []; du = []
    for i in range(n + 1):
        t = i / n; x = (1-t)**2*x0 + 2*t*(1-t)*cx + t*t*x1; y = (1-t)**2*y0 + 2*t*(1-t)*cy + t*t*y1
        dx, dy = 2*(1-t)*(cx-x0) + 2*t*(x1-cx), 2*(1-t)*(cy-y0) + 2*t*(y1-cy); l = math.hypot(dx, dy)
        r = w / 2 * min(1, .12 + 2.6 * t) * min(1, .55 + 3 * (1 - t)); tr.append((x - dy/l*r, y + dx/l*r)); du.append((x + dy/l*r, y - dx/l*r))
    return to("M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in tr + du[::-1]) + "Z", "#1f1613", .8, "#1f1613")
# mỗi chân mày: từ đuôi (ngoài) vào đầu (trong)
MAY_T = {"cao": (((545, 409), (568, 392), (600, 401)), ((714, 381), (688, 362), (648, 383))), "gian": (((545, 404), (575, 404), (606, 422)), ((714, 382), (684, 383), (645, 408))),
         "buon": (((543, 417), (570, 413), (598, 396)), ((716, 397), (690, 390), (650, 382))), "thuong": (((543, 414), (568, 401), (602, 409)), ((715, 388), (688, 375), (646, 397)))}

#            mắt trái, mắt phải, mày, miệng
MAT = {"vui": ("mo", "mo", "thuong", "vui"), "cuoi": ("cuoi", "cuoi", "cao", "cuoi"), "soc": ("to", "to", "cao", "soc"), "gian": ("nua", "nua", "gian", "gian"),
       "buon": ("mo", "mo", "buon", "buon"), "nghi": ("nua", "nua", "thuong", "nghi"), "yeu": ("tim", "tim", "cao", "cuoi"), "met": ("nham", "nham", "buon", "met")}

def ban_tay(who, kieu):
    """Bàn tay quanh gốc (0,0) = cổ tay, ngón hướng lên (y âm). Trả svg."""
    a, b = DA[who]
    if kieu == "nam":     # bàn tay thả lỏng / khum lại để cầm đồ
        d = "M-13 3 C-19 -6 -20 -20 -16 -31 C-12 -41 10 -42 16 -31 C20 -20 18 -6 13 3 Q0 8 -13 3Z"
        return to(d, a, 3.3) + to("M-12 2 C-18 -6 -18.5 -20 -15 -30 C-13 -14 -8 -3 11 3 Q0 7 -12 2Z", b) + net("M-7 -37 V-27 M1 -38.5 V-28 M9 -36.5 V-27", 2.3) + f'<path d="M17 -5 Q22 -14 18 -24" stroke="{I}" stroke-width="13.5" fill="none" stroke-linecap="round"/><path d="M16 -4 Q21.5 -14 18 -24" stroke="{a}" stroke-width="7.6" fill="none" stroke-linecap="round"/>'
    ng = {
        "xoe": (((-17, -26, -27, -47), (-6, -31, -10, -57), (6, -31, 8, -57), (16, -27, 25, -49)), (13, -12, 32, -25)),
        "chi": (((1, -26, 3, -58),), None), "like": ((), (3, -24, 1, -55)), "nam": ((), None), "V": (((-7, -28, -15, -58), (7, -28, 15, -58)), None)}[kieu]
    o = ""; segs = [(s, 11.5) for s in ng[0]] + ([(ng[1], 12.5)] if ng[1] else [])
    palm = "M-15 2 C-22 -8 -23 -24 -17 -31 C-10 -37 11 -37 17 -31 C23 -24 22 -8 15 2 Q0 8 -15 2Z"
    for (x0, y0, x1, y1), w in segs: o += f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{I}" stroke-width="{w+6}" stroke-linecap="round"/>'
    o += to(palm, a, 6.4) + "".join(f'<path d="M{x0} {y0} L{x1} {y1}" stroke="{a}" stroke-width="{w}" stroke-linecap="round"/>' for (x0, y0, x1, y1), w in segs)
    o += to(palm, a) + to("M-15 2 C-22 -8 -23 -24 -17 -31 C-16 -14 -9 -3 13 3 Q0 8 -15 2Z", b)
    if kieu == "xoe": o += net("M9 -8 Q3 -13 5 -21", 2.2)
    else:   # ngón gập lại
        n = {"chi": (-13, -4.5, 12), "V": (-13, 13), "like": (), "nam": (-13.5, -4.5, 4.5, 13.5)}[kieu]
        for x in n: o += f'<rect x="{x-5}" y="-34" width="10" height="17" rx="5" fill="{a}" stroke="{I}" stroke-width="2.5"/>'
        if kieu == "like":
            for i in range(4): o += f'<rect x="-21" y="{-28+i*7.4}" width="22" height="8.6" rx="4.3" fill="{a}" stroke="{I}" stroke-width="2.4"/>'
        else: o += f'<path d="M15 -9 Q4 -20 -9 -14" stroke="{I}" stroke-width="12.5" fill="none" stroke-linecap="round"/><path d="M16 -8 Q4 -20 -9 -14" stroke="{a}" stroke-width="7.8" fill="none" stroke-linecap="round"/>'
    return o

def _mieng(who, kieu, noi):
    cx, cy, r, f = (271, 530, 1.0, 5) if who == "G" else (641, 484, 1.0, -9)
    W, T, L = "#8a4343", "#e67b7b", 3.4
    o = ""
    if noi > .05 and kieu != "le":
        w, h = 11 + 13 * noi, 5 + 24 * noi
        if kieu in ("buon", "gian", "met"):
            tr = f"M{-w} {h*.62} C{-w} {-h*.35} {-w*.6} {-h*.55} 0 {-h*.55} C{w*.6} {-h*.55} {w} {-h*.35} {w} {h*.62} Q0 {h*.38} {-w} {h*.62}Z"
        elif kieu == "soc":
            tr = f"M0 {-h*.7} C{w*.95} {-h*.7} {w*.95} {h*.85} 0 {h*.85} C{-w*.95} {h*.85} {-w*.95} {-h*.7} 0 {-h*.7}Z"
        else:
            tr = f"M{-w} {-h*.42} Q0 {-h*.22} {w} {-h*.42} Q{w+2} {-h*.3} {w} {-h*.1} C{w*.8} {h*.7} {w*.35} {h*.8} 0 {h*.8} C{-w*.35} {h*.8} {-w*.8} {h*.7} {-w} {-h*.1} Q{-w-2} {-h*.3} {-w} {-h*.42}Z"
        o = f'<clipPath id="mi"><path d="{tr}"/></clipPath>' + to(tr, W) + f'<g clip-path="url(#mi)"><ellipse cx="1" cy="{h*.85}" rx="{w*.62}" ry="{h*.5}" fill="{T}" stroke="{I}" stroke-width="2"/>'
        if noi > .3 and kieu not in ("soc", "buon", "met"): o += f'<path d="M{-w} {-h*.7} H{w} V{-h*.14} Q0 {h*.1} {-w} {-h*.14}Z" fill="#fff" stroke="{I}" stroke-width="1.8"/>'
        o += "</g>" + to(tr, "none", L)
    elif kieu == "cuoi":
        tr = "M-35 -13 Q0 -3 35 -13 Q40 -12 38 -3 C32 17 16 26 0 26 C-16 26 -32 17 -38 -3 Q-40 -12 -35 -13Z"
        o = f'<clipPath id="mi"><path d="{tr}"/></clipPath>' + to(tr, W) + f'<g clip-path="url(#mi)"><path d="M-40 -20 H40 V-5 Q0 9 -40 -5Z" fill="#fff" stroke="{I}" stroke-width="2.2"/><ellipse cx="2" cy="25" rx="20" ry="11" fill="{T}" stroke="{I}" stroke-width="2.2"/></g>' + to(tr, "none", L)
    elif kieu == "soc": o = f'<ellipse cx="0" cy="3" rx="9" ry="12" fill="{W}" stroke="{I}" stroke-width="{L}"/>'
    elif kieu == "gian": o = net("M-17 6 Q-2 -7 17 5", L)
    elif kieu == "buon": o = net("M-15 7 Q0 -7 15 7", L)
    elif kieu == "nghi": o = net("M-12 2 Q0 -2 14 -3", L)
    elif kieu == "met": o = net("M-19 2 Q-13 -5 -7 1 Q-1 7 5 0 Q11 -6 18 1", L)
    else: o = net("M-20 -4 Q0 13 21 -5", L) + net("M-23 -2.5 Q-20 -3 -18 -6.5 M19 -7.5 Q21 -4 24.5 -4", 2.6)
    if who == "T" and kieu in ("vui",) and noi <= .05: o = net("M-28 -5 Q3 17 33 -7", L) + net("M29 -10 Q35 -8 36 -3", 2.8)
    return f'<g transform="translate({cx} {cy}) rotate({f}) scale({r})">{o}</g>'


TAM_MAT = {"G": ((224, 466), (330, 474)), "T": ((576, 440), (684, 427))}
TAM_MIENG = {"G": (271, 530), "T": (641, 484)}
def mat(who, ben, kieu, nx, ny): return (_mat_G if who == "G" else _mat_T)(ben, kieu, nx, ny)
def may(who, kieu): return "".join(_may(d) if who == "G" else _day(d) for d in (MAY_G if who == "G" else MAY_T)[kieu])
def mieng(who, kieu, noi): return _mieng(who, kieu, noi)
def co_tay_ao(who, w):
    ao, bong, ink = AO[who]
    return to(f"M{-w} 6 Q{-w-2} -4 {-w+3} -15 Q0 -9 {w-3} -15 Q{w+2} -4 {w} 6 Q0 15 {-w} 6Z", ao, 3.4, ink) + to(f"M{-w+1.5} 6 Q{-w} -3 {-w+4.5} -12 L{-w+12} -10 Q{-w+8} 0 {-w+11} 9Z", bong)
