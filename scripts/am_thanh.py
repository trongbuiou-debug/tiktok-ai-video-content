"""Kho hiệu ứng âm thanh, tự tạo bằng code nên không dính bản quyền (không lấy mẫu từ bản ghi nào).

  python scripts/am_thanh.py            # liệt kê tên và cách dùng
  python scripts/am_thanh.py THU_MUC    # xuất cả kho ra .mp3 để dùng trong CapCut

Trong canh.py: TIENG = [(cảnh, câu, mốc, "ten"[, độ to])] hoặc ev()/once(). Tên bắt đầu bằng g_ là câu chêm có sẵn trong am-thanh/giong/.
"""
import os, subprocess, sys, wave
import numpy as np
SR = 44100
GIONG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "am-thanh", "giong")
_r = np.random.default_rng(1)

# ---------- đồ nghề ----------
def T(s): return np.arange(int(s * SR)) / SR
def S(f, t=None):                       # sóng sin theo tần số thay đổi
    f = np.broadcast_to(f, t.shape) if t is not None else f
    return np.sin(2 * np.pi * np.cumsum(f) / SR)
def cua(f, t, n=14):                    # răng cưa mềm (cộng bồi âm)
    p = 2 * np.pi * np.cumsum(np.broadcast_to(f, t.shape)) / SR; fm = float(np.max(f))
    return sum(np.sin(k * p) / k for k in range(1, n + 1) if k * fm < 16000)
def on(n): return _r.standard_normal(int(n))
def loc(x, lo, hi):                     # lọc dải tần, mép mềm
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / np.sqrt(1 + (lo / np.maximum(f, 1)) ** 6) / np.sqrt(1 + (f / hi) ** 6), len(x))
def vang(x, giay=.8, uot=.35):          # tiếng vang phòng
    t = T(giay); h = loc(on(len(t)), 150, 5000) * np.exp(-t * 5 / giay); h /= np.sqrt((h ** 2).sum())
    n = len(x) + len(h); N = 1 << (n - 1).bit_length()
    w = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(h, N), N)[:n]; y = np.zeros(n); y[:len(x)] = x
    return y + uot * w
def ghep(*ph):                          # (giây bắt đầu, âm)
    n = max(int(a * SR) + len(x) for a, x in ph); y = np.zeros(n)
    for a, x in ph: a = int(a * SR); y[a:a + len(x)] += x
    return y
def meo(x, k=2.5): return np.tanh(k * x / (np.abs(x).max() + 1e-9))
def loa(x, k=.55): # thêm bồi âm giữa để loa điện thoại (mất tiếng dưới 200 Hz) vẫn nghe ra cú đập trầm
    y = loc(np.tanh(9 * x / (np.abs(x).max() + 1e-9)), 220, 1600); return x / (np.abs(x).max() + 1e-9) + k * y / (np.abs(y).max() + 1e-9)
def e(t, a, d): return np.minimum(t / a, 1) * np.exp(-t / d)
def cong(t, dai, a=.01, r=.05): return np.clip(np.minimum(t / a, (dai - t) / r), 0, 1)

# ---------- va đập ----------
def boom():
    t = T(1.1); return vang(meo(S(48 + 90 * np.exp(-t * 22)) * np.exp(-t * 3.6) + .35 * loc(on(len(t)), 60, 900) * np.exp(-t * 28), 3), 1.5, .4)
def dum():
    t = T(.5); x = meo(S(55 + 110 * np.exp(-t * 30)) * np.exp(-t * 8), 2.5); return vang(ghep((0, x), (.2, x * 1.1)), .9, .3)
def dam():
    t = T(.28); return meo(S(70 + 190 * np.exp(-t * 40)) * np.exp(-t * 15) + .8 * loc(on(len(t)), 300, 3500) * np.exp(-t * 45), 3)
def tat():
    t = T(.22); return vang(loc(on(len(t)), 900, 7000) * (np.exp(-t * 60) + .25 * np.exp(-t * 18)) + .4 * S(420 * np.exp(-t * 14) + 140) * np.exp(-t * 35), .35, .3)
def bonk():
    t = T(.4); return meo((S(430 - 70 * np.minimum(t * 8, 1)) + .5 * S(1130, t) * np.exp(-t * 25)) * np.exp(-t * 14), 1.8)
def keng():
    t = T(1.3); return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in ((523, 1, 4), (1187, .8, 5), (1741, .7, 6), (2633, .5, 8), (3911, .35, 11))) + .5 * loc(on(len(t)), 1500, 9000) * np.exp(-t * 70)
def no():
    t = T(1.5); return vang(meo(loc(on(len(t)), 30, 1300) * np.exp(-t * 4) + .9 * S(38 + 60 * np.exp(-t * 9)) * np.exp(-t * 3), 4), 1.4, .4)
def vo():
    t = T(.9); x = loc(on(len(t)), 2500, 14000) * np.exp(-t * 16)
    for _ in range(26):
        a = _r.uniform(0, .38) ** 1.4; f = _r.uniform(2300, 8200); x += .33 * np.where(t > a, np.sin(2 * np.pi * f * t) * np.exp(-np.maximum(t - a, 0) * 26), 0)
    return x
def thud():
    t = T(.3); return meo(S(150 * np.exp(-t * 14) + 45) * np.exp(-t * 12) + .15 * on(len(t)) * np.exp(-t * 60), 2)
def rop():
    t = T(.26); x = on(len(t)) * (_r.random(len(t)) > .8); return loc(x, 500, 9000) * np.exp(-((t * 13) % 1) * 3) * np.exp(-t * 6)
def gay():      # gãy rắc
    return ghep((0, rop()), (.05, tat()), (.09, rop() * .8), (.1, thud() * .7))

# ---------- hài ----------
def boing():
    t = T(.75); return S(210 + 170 * t / .75 + 80 * np.sin(2 * np.pi * 13 * t) * np.exp(-t * 3.5)) * e(t, .004, .25) + .3 * S(420 + 340 * t / .75 + 160 * np.sin(2 * np.pi * 13 * t) * np.exp(-t * 3.5)) * e(t, .004, .18)
def huyt_len():
    t = T(.6); return S(500 + 1500 * (t / .6) ** 1.4 + 18 * np.sin(2 * np.pi * 7 * t)) * cong(t, .6, .03, .05) + .05 * loc(on(len(t)), 1000, 5000)
def huyt_xuong():
    t = T(.85); return S(1900 - 1550 * (t / .85) ** .8 + 25 * np.sin(2 * np.pi * 7 * t)) * cong(t, .85, .03, .1) + .05 * loc(on(len(t)), 800, 4000) * cong(t, .85)
def bum():      # xì hơi
    t = T(.62); f = 92 - 38 * t / .62 + 14 * np.convolve(on(len(t)), np.ones(900) / 30, "same") * .5
    p = np.cumsum(f) / SR % 1; return loc(meo((np.exp(-p * 7) - .14) * (1 + .3 * np.sin(2 * np.pi * 21 * t)), 2.5), 70, 1500) * cong(t, .62, .01, .12)
def quac():
    def q(d):
        t = T(d); x = cua(310 - 70 * t / d, t, 22); return (loc(x, 700, 1500) + .7 * loc(x, 2200, 3200)) * cong(t, d, .012, .06)
    return ghep((0, q(.17)), (.22, q(.23)))
def hihi():
    t = T(.7); p = (t * 9) % 1; return S(1050 + 300 * (1 - p) - 130 * t) * np.exp(-p * 4) * np.minimum(p * 20, 1)
def ngo():      # kèn thất vọng
    P = []
    for k, (f, d) in enumerate(((311, .3), (294, .3), (277, .3), (262, .85))):
        t = T(d); ff = f * (1 + (.022 * np.sin(2 * np.pi * 6 * t) if k == 3 else 0) - (.05 * t / d if k == 3 else 0)); P.append((k * .33, loc(cua(ff, t), 150, 1900 + 700 * (k == 3)) * cong(t, d, .03, .12 if k < 3 else .3)))
    return vang(ghep(*P), .6, .2)
def vi_cam():   # vĩ cầm sầu thảm
    P = []
    for a, f, d in ((0, 659, .55), (.5, 587, .4), (.85, 523, .4), (1.2, 494, 1.0)):
        t = T(d); P.append((a, loc(cua(f * (1 + .011 * np.sin(2 * np.pi * 5.8 * t) * np.minimum(t * 5, 1)), t, 16), 400, 5200) * cong(t, d, .07, .12)))
    return vang(ghep(*P), 1.2, .4)
def de():       # dế kêu giữa khoảng lặng quê
    t = T(1.7); c = (t % .56); return np.sin(2 * np.pi * 4350 * t) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 27 * t))) * (c < .26) * np.sin(np.pi * np.minimum(c / .26, 1))
def ken():      # còi hơi
    def k(d): t = T(d); return meo(sum(cua(f * (1 - .06 * np.exp(-t * 40)), t, 10) for f in (466, 469, 587, 698)), 2) * cong(t, d, .008, .04)
    return vang(ghep((0, k(.13)), (.18, k(.13)), (.36, k(.6))), .5, .2)
def chut():     # hôn gió
    t = T(.16); a = S(900 + 1500 * (t / .16) ** 2) * cong(t, .16, .05, .01) * .5 + loc(on(len(t)), 1500, 6000) * np.exp(-((t - .13) / .012) ** 2) * 1.4
    return ghep((0, a), (.24, a))
def meo_tieng():  # méo mó kỹ thuật số
    t = T(.38); q = np.floor(t * 34); f = 200 + 1700 * ((q * 7919) % 13) / 13; return np.sign(S(f)) * (((q * 31) % 5) > 0) * .7 + .4 * np.round(on(len(t)) * 1.5) / 3 * (((q * 17) % 3) == 0)
def dung_dia():   # xước đĩa, dừng phim
    t = T(.62); v = np.where(t < .2, np.sin(np.pi * t / .2), np.where(t < .34, -.8 * np.sin(np.pi * (t - .2) / .14), 1.3 * np.exp(-(t - .34) * 7) * (t > .34)))
    return (loc(on(len(t)), 700, 5500) * .8 + cua(np.abs(v) * 1500 + 90, t, 8) * .7) * np.abs(v) ** .6
def quay_so():    # đứng hình, đầu óc đang tải
    t = T(.9); q = np.floor(t * 11) / 11; return (S(1100 + 500 * np.sin(q * 90)) + S(1950 + 400 * np.cos(q * 47))) * .4 + .25 * loc(on(len(t)), 1000, 4000)

# ---------- hồi hộp ----------
def dun_dun():
    def h(f, d): t = T(d); return meo(sum(loc(cua(f * m, t, 12), 40, 2400) for m in (1, 1.5, 2, 2.378)) * cong(t, d, .012, d * .55), 1.6)
    return vang(ghep((0, h(98, .24)), (.27, h(98, .24)), (.56, h(77.8, 1.25))), 1.2, .4)
def don():        # dồn lên trước cú lật
    t = T(1.1); u = t / 1.1; return (loc(on(len(t)), 800, 9000) * .7 + cua(130 * 2 ** (u * 2.2), t, 8) * .5) * u ** 2.2 * cong(t, 1.1, .01, .012)
def tim():
    t = T(.22); b = S(48 + 40 * np.exp(-t * 30)) * np.exp(-t * 16); return meo(ghep((0, b), (.2, b * .7), (.62, b), (.82, b * .7)), 2.4)
def trong_don():
    P = [(k * .045, dam_nhe() * (.35 + .65 * k / 22)) for k in range(22)]; t = T(1.0); P.append((1.02, loc(on(len(t)), 3000, 14000) * np.exp(-t * 5) * 1.1)); P.append((1.02, dam())); return ghep(*P)
def dam_nhe(): t = T(.09); return loc(on(len(t)), 250, 6000) * np.exp(-t * 45) + .6 * S(190, t) * np.exp(-t * 40)
def nghi():       # nghi ngờ, bị bắt quả tang
    P = []
    for a, f in ((0, 220), (.16, 233), (.32, 311), (.62, 294)): t = T(.5); P.append((a, (np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) + .3 * np.sin(2 * np.pi * f / 2 * t)) * np.exp(-t * 7)))
    return vang(ghep(*P), .8, .35)
def bao_dong(): t = T(1.0); return meo(S(np.where((t * 4) % 1 < .5, 880, 660) * 1.0) + .4 * S(np.where((t * 4) % 1 < .5, 1760, 1320) * 1.0), 2) * cong(t, 1.0)
def tic(): t = T(.05); return np.sin(2 * np.pi * 2100 * t) * np.exp(-t * 130)
def buzz():
    t = T(.5); return meo(cua(118, t, 14) + cua(125, t, 14), 2.2) * cong(t, .5, .005, .06)

# ---------- chuyển động ----------
def pop(): t = T(.12); return S(900 * np.exp(-t * 25) + 320) * e(t, .002, .04)
def bup(): t = T(.09); return S(500 + 1500 * t / .09) * e(t, .002, .03)
def phich(): t = T(.16); return S(320 * np.exp(-t * 22) + 90) * e(t, .002, .05) + .3 * pop_dai(t)
def pop_dai(t): return S(800 * np.exp(-t * 25) + 260) * e(t, .002, .03)
def whoosh():
    t = T(.38); k = np.exp(-((t - .17) / .08) ** 2); return (loc(on(len(t)), 300, 2500) + .5 * loc(on(len(t)), 2000, 9000) * np.minimum(t / .2, 1)) * k
def vut():        # vút gắt, dùng khi lia máy, vật bay
    t = T(.26); return (loc(on(len(t)), 1500, 9000) + .3 * S(1500 - 1000 * t / .26)) * np.exp(-((t - .12) / .045) ** 2)
def drip(): t = T(.15); return S(600 + 2200 * t / .15) * e(t, .002, .035)
def slurp(): t = T(.6); return (loc(on(len(t)), 400, 5000) * (1 + .8 * np.sin(2 * np.pi * 19 * t)) * .6 + S(300 + 1100 * (t / .6) ** 2) * .4) * cong(t, .6, .08, .06)
def nuoc():       # ùm xuống nước
    t = T(.8); x = loc(on(len(t)), 250, 4500) * e(t, .015, .2)
    for _ in range(9): a = _r.uniform(.12, .55); f = _r.uniform(400, 1100); u = np.maximum(t - a, 0); x += .35 * (t > a) * np.sin(2 * np.pi * (f * u + 2500 * u * u)) * np.exp(-u * 28)
    return x
def suck():
    t = T(1.6); return (loc(on(len(t)), 300, 6000) * .6 + cua(180 + 120 * np.minimum(t / .4, 1), t, 8) * .3) * cong(t, 1.6, .15, .3)
def blow(): t = T(.6); return loc(on(len(t)), 120, 1500) * np.minimum(t / .05, 1) * np.exp(-t * 4)
def click(): t = T(.05); return on(len(t)) * np.exp(-t * 200)
def chup(): return ghep((0, click()), (.07, loc(on(SR // 12), 1500, 9000) * np.exp(-T(1 / 12)[:SR // 12] * 40)), (.13, click() * .8))
def ruc():        # nước sôi, bụng réo
    t = T(1.1); x = np.zeros(len(t))
    for _ in range(26): a = _r.uniform(0, 1); f = _r.uniform(140, 420); u = np.maximum(t - a, 0); x += (t > a) * np.sin(2 * np.pi * (f * u + 1400 * u * u)) * np.exp(-u * 24)
    return x
def set_():       # sét đánh
    t = T(1.6); return vang(meo(on(len(t)) * np.exp(-t * 30) + loc(on(len(t)), 30, 500) * np.exp(-t * 2.4) * 2.2, 3), 1.2, .35)

# ---------- thắng, lộ hàng, chốt đơn ----------
def ding(): t = T(1.0); return (np.sin(2 * np.pi * 1568 * t) + .5 * np.sin(2 * np.pi * 2349 * t) + .25 * np.sin(2 * np.pi * 4186 * t) * np.exp(-t * 8)) * np.exp(-t * 5)
def clink(): t = T(.6); return (np.sin(2 * np.pi * 2637 * t) + np.sin(2 * np.pi * 3520 * t) * .6) * np.exp(-t * 9)
def lap_lanh():
    return vang(ghep(*[(k * .055, clink_f(f)) for k, f in enumerate((1568, 1976, 2349, 3136, 3951, 4699))]), .9, .35)
def clink_f(f): t = T(.5); return np.sin(2 * np.pi * f * t) * np.exp(-t * 9)
def tada():
    P = [(0, ken_dong((392, 494, 587), .14)), (.17, ken_dong((523, 659, 784, 1047), .95))]; t = T(.9); P.append((.17, loc(on(len(t)), 4000, 14000) * np.exp(-t * 6) * .8)); return vang(ghep(*P), .8, .3)
def ken_dong(fs, d): t = T(d); return sum(loc(cua(f, t, 10), 150, 4200) for f in fs) * cong(t, d, .02, d * .4) / len(fs) * 1.6
def thang():
    P = [(a, ken_dong((f, f * 1.25, f * 1.5), d)) for a, f, d in ((0, 523, .11), (.13, 523, .11), (.26, 523, .11), (.39, 698, .7))]; return vang(ghep(*P), .7, .3)
def thien_than(): # aaaa hào quang sản phẩm
    t = T(1.7); x = sum(cua(f * (1 + .006 * np.sin(2 * np.pi * 5.2 * t + k)), t, 12) for k, f in enumerate((262, 330, 392, 523, 526, 659)))
    return vang((loc(x, 600, 1200) + .5 * loc(x, 2300, 3300) + .25 * loc(x, 200, 600)) * cong(t, 1.7, .25, .6), 1.6, .6)
def len_cap(): return ghep(*[(k * .07, np.sign(np.sin(2 * np.pi * f * T(.09))) * cong(T(.09), .09, .003, .02)) for k, f in enumerate((523, 659, 784, 1047, 1319, 1568))])
def kaching():
    t = T(.9); c = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 6) for f in (2093, 2637, 3322)); return ghep((0, click()), (.05, rop() * .5), (.12, c), (.2, c * .6))
def chuong():
    t = T(1.3); g = lambda f, a: np.where(t > a, np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t), 0) * np.exp(-np.maximum(t - a, 0) * 4.5); return g(659, 0) + g(523, .42)
def dien_thoai():
    t = T(.9); return (np.sin(2 * np.pi * 1320 * t) + np.sin(2 * np.pi * 1056 * t)) * (np.sin(2 * np.pi * 22 * t) > 0) * ((t % .45) < .34)

# tên: (hàm, độ to so với giọng nói, dùng khi nào)
KHO = {   # độ to ở đây là tương quan giữa các tiếng với nhau; mức chung so với lời thoại chỉnh trong sfx_mix4.py
 "boom": (boom, 1.25, "cú đập trầm kiểu meme, ngay sau câu cà khịa hoặc lúc zoom mặt"), "dum": (dum, 1.1, "hai nhịp trống nặng, chữ to hiện ra"),
 "dam": (dam, 1.0, "đấm, chữ đỏ đập vô màn hình"), "tat": (tat, 1.1, "cái tát, vật bay trúng mặt"), "bonk": (bonk, 1.0, "gõ đầu, nói ngu bị phạt"),
 "keng": (keng, .75, "chảo rơi, va kim loại"), "no": (no, 1.15, "nổ tung"), "vo": (vo, .8, "vỡ kính, tan nát cõi lòng"), "thud": (thud, .95, "té, tiếp đất"),
 "rop": (rop, .8, "nứt, cắn giòn"), "gay": (gay, 1.15, "gãy rắc"), "set": (set_, 1.1, "sét, tin sốc"),
 "boing": (boing, .8, "nảy lò xo"), "huyt_len": (huyt_len, .6, "bay lên, kéo lên"), "huyt_xuong": (huyt_xuong, .6, "rớt xuống, xìu"), "bum": (bum, .9, "xì hơi, quê độ"),
 "quac": (quac, .75, "vịt kêu, câu trả lời ngớ ngẩn"), "hihi": (hihi, .5, "nhân vật mini cười"), "ngo": (ngo, .85, "kèn thất vọng, cú lật hụt"), "vi_cam": (vi_cam, .75, "than thân trách phận"),
 "de": (de, .35, "im lặng quê, không ai trả lời"), "ken": (ken, .7, "còi hơi, ăn mừng lố"), "chut": (chut, .8, "hôn gió"), "meo": (meo_tieng, .55, "lỗi hình, não đứng"),
 "dung_dia": (dung_dia, .95, "xước đĩa, dừng phim khi có gì sai sai"), "quay_so": (quay_so, .45, "đang load não"),
 "dun_dun": (dun_dun, 1.05, "đùn đùn đùnnn, lộ chuyện"), "don": (don, .75, "dồn lên 1,1 giây rồi mới lật"), "tim": (tim, 1.0, "tim đập"), "trong_don": (trong_don, .85, "trống dồn rồi xoèn, trước lúc lộ hàng"),
 "nghi": (nghi, .7, "nghi ngờ, liếc xéo"), "bao_dong": (bao_dong, .55, "báo động, hết giờ"), "tic": (tic, .5, "đồng hồ"), "buzz": (buzz, .7, "sai rồi"),
 "pop": (pop, .6, "nhãn bật ra"), "phich": (phich, .75, "nhãn nặng bật ra"), "bup": (bup, .55, "vật nhỏ biến mất"), "whoosh": (whoosh, .8, "chuyển cảnh"), "vut": (vut, .8, "vật bay, lia máy gắt"),
 "drip": (drip, .5, "giọt nước"), "slurp": (slurp, .8, "liếm, húp"), "nuoc": (nuoc, .85, "ùm xuống nước"), "suck": (suck, .8, "máy hút"), "blow": (blow, .9, "thổi"), "click": (click, .6, "bấm nút"),
 "chup": (chup, .9, "chụp hình"), "ruc": (ruc, .7, "nước sôi, bụng réo"),
 "ding": (ding, .6, "đúng rồi"), "clink": (clink, .5, "cụng ly"), "lap_lanh": (lap_lanh, .55, "bóng loáng"), "tada": (tada, .8, "ra mắt"), "thang": (thang, .75, "chiến thắng"),
 "thien_than": (thien_than, .75, "hào quang khi lộ sản phẩm"), "len_cap": (len_cap, .4, "lên cấp"), "kaching": (kaching, .7, "giỏ hàng"), "chuong": (chuong, .7, "chuông cửa"), "dien_thoai": (dien_thoai, .5, "má gọi"),
}
TRAM = {"boom", "dum", "dam", "thud", "no", "tim", "dun_dun", "phich"}
_da = {}
def lay(ten):
    """Trả về sóng âm đã chỉnh độ to (đo ở đoạn lớn nhất, 1.0 là ngang giọng nói)."""
    if ten not in _da:
        if ten.startswith("g_"):
            f = os.path.join(GIONG, ten + ".mp3")
            if not os.path.exists(f): sys.exit(f"Không có câu chêm {ten}. Xem thư mục am-thanh/giong.")
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
            x, to = np.frombuffer(raw, np.float32).astype(float), 1.0
        else:
            if ten not in KHO: sys.exit(f"Không có hiệu ứng '{ten}'. Chạy am_thanh.py để xem danh sách.")
            global _r
            _r = np.random.default_rng(sum(map(ord, ten))); ham, to, _ = KHO[ten]; x = ham()
            if ten in TRAM: x = loa(x)
        x = x - x.mean(); w = min(len(x), int(.12 * SR)); do = lambda q: np.sqrt(np.convolve(q ** 2, np.ones(w) / w, "valid").max()); r = .4 * do(x) + .6 * do(loc(x, 220, 20000))
        k = min(.22 / (r + 1e-9), .98 / (np.abs(x).max() + 1e-9)); m = min(len(x) // 4, 400); x = x * k * to; x[-m:] *= np.linspace(1, 0, m); _da[ten] = x
    return _da[ten]
def co_san(): return list(KHO) + (sorted(f[:-4] for f in os.listdir(GIONG) if f.endswith(".mp3")) if os.path.isdir(GIONG) else [])

if __name__ == "__main__":
    if len(sys.argv) < 2:
        for k in co_san(): print(f"{k:12} {KHO[k][2] if k in KHO else 'câu chêm giọng máy'}")
    else:
        os.makedirs(sys.argv[1], exist_ok=True)
        for k in co_san():
            x = np.clip(lay(k) * 1.5, -1, 1)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "128k", os.path.join(sys.argv[1], k + ".mp3")], input=(x * 32767).astype(np.int16).tobytes(), check=True)
        print(len(co_san()), "file trong", sys.argv[1])
