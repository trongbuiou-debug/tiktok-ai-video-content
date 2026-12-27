"""Tạo lại kho tiếng thật trong tieng-that/. Mọi tiếng lấy từ Freesound qua bộ FSD50K, chỉ lấy bản có giấy phép CC0 (dùng buôn bán được, không cần ghi tên).
  python3 lam_kho_tieng.py THU_MUC_TAM    (thư mục tạm chứa clip gốc và bảng thông tin tải về)"""
import json, os, subprocess, sys, wave
import numpy as np
T, RA = sys.argv[1], os.path.join(os.path.dirname(os.path.abspath(__file__)), "tieng-that"); SR = 44100; HF = "https://huggingface.co/datasets/Fhrozen/FSD50k/resolve/main/"
# tên: (mã Freesound, bắt đầu, dài, tan dần cuối, dùng khi nào)
KHO = {
 "vut": (402238, .22, .75, .3, "đồ vật bay vô, máy lia"), "vut2": (402204, .10, .7, .3, "máy lia nhẹ"), "vut_cao": (425694, .08, .5, .2, "đồ nhỏ bay nhanh"), "vut_ngan": (395368, .02, .28, .08, "nhãn trượt vô"), "vut_hoat_hinh": (142348, 0, .52, .1, "chạy vụt kiểu phim hoạt hình"),
 "bop": (434143, .66, .22, .08, "nút chai bật, nhãn chữ hiện ra"), "bop2": (353241, .12, .22, .08, "nhãn nhỏ hiện ra"), "bong_bong": (168861, .20, .30, .1, "bong bóng vỡ"), "bong_no": (324529, .54, .35, .15, "bong bóng nổ, chữ to đập vô"),
 "chup": (271010, .72, .30, .08, "máy ảnh tách, đổi hình, tích từng mục"), "bung_tay": (361758, .07, .30, .12, "búng tay, nảy ra ý"), "bung_tay2": (325265, .60, .22, .05, "búng tay nhẹ"),
 "rac": (164472, .14, .62, .2, "gãy, trẹo cổ"), "gion": (379343, .04, .30, .1, "cắn giòn"),
 "nem": (405705, 0, .45, .2, "té xuống nệm, đặt gối"), "bich": (346694, .44, .55, .2, "người té"), "bich_nang": (332668, .02, .45, .15, "đồ nặng rớt"), "vai": (280205, 3.80, .45, .15, "phủ mền, quần áo rớt"), "vai2": (280205, 7.15, .5, .15, "vải phất"),
 "no_may": (412435, .0, 1.5, .5, "nổ máy xe"), "rong_ga": (406387, 1.2, 2.6, 1.2, "xe phóng đi"), "coi": (406170, .22, .62, .12, "còi xe"), "chuong_xe": (267900, .02, .9, .5, "chuông xe đạp"),
 "tien": (351304, .05, 1.5, .7, "cha ching, giỏ hàng, tiền"), "xu": (422671, 0, .9, .3, "đồng xu rớt"), "tat_giay": (383201, .46, .25, .08, "đập tờ giấy vô mặt"), "giay": (426816, .4, .5, .15, "giấy sột soạt"), "xe_giay": (389465, .70, .45, .1, "xé giấy"), "phet": (428338, 1.38, .32, .08, "gạch chân, kẻ đường"),
 "lap_lanh": (399234, .55, 2.6, 1.4, "chuông gió lướt, lộ hàng"), "chuong_gio": (246258, .30, .8, .4, "lấp lánh ngắn"), "ding": (434627, 0, .9, .5, "đúng rồi"), "chuong_ban": (394625, .12, 1.3, .7, "chuông gọi phục vụ"), "ly": (404477, .22, .55, .25, "cụng ly"), "tach": (406717, .42, .5, .25, "tách trà"),
 "hit_ha": (414213, .52, .48, .08, "hít một hơi, giật mình"), "giat_minh": (363586, .10, .5, .15, "bé gái giật mình"), "dam_dong_o": (324895, .95, 1.1, .4, "đám đông ồ lên"), "tho_dai": (399642, 1.25, .75, .25, "thở dài"), "ngay": (419783, 2.05, 1.7, .4, "ngáy"), "cuoi_khuc_khich": (351170, .18, .33, .05, "cười khúc khích"), "cuoi_be": (343991, .14, .7, .15, "em bé cười"), "vo_tay": (432329, .5, 2.6, 1.2, "vỗ tay ăn mừng"),
 "xuoc_dia": (431779, .60, .80, .15, "xước đĩa, khựng lại"), "dong_ho": (416619, .07, 1.2, .1, "tích tắc"), "trong_don": (424927, 3.6, 2.0, .7, "trống dồn rồi đập"), "chum_choe": (411365, 0, 1.2, .7, "chũm chọe"), "no_tram": (430977, 0, 1.6, .9, "cú đập trầm"), "de": (428679, 1.0, 1.5, .4, "dế kêu, quê"), "vit": (418509, 0, .30, .08, "vịt kêu"), "chit": (365517, .38, .35, .1, "đồ chơi chít chít"), "bat_nay": (82801, .92, .85, .4, "bật thước, nảy lò xo"), "ben": (164089, .22, .45, .08, "chuông báo sai"),
 "nen_de": (220281, 2, 12, .6, "nền: đêm có dế"), "nen_pho": (50920, 1, 12, .6, "nền: xe cộ ngoài đường"), "nen_quan": (363712, .1, 5.6, .5, "nền: quán đông người"),
}
NOT = {"g5": 373368, "c6": 373365, "g6": 373369, "c7": 373366, "d3": 375026, "c3": 374995, "a#2": 374961, "a2": 375078}
D = {}
for f, s in (("dev", "dev"), ("eval", "eval")):
    p = os.path.join(T, f + ".json")
    if not os.path.exists(p): subprocess.run(["curl", "-sfL", "-o", p, f"{HF}metadata/{f}_clips_info_FSD50K.json"], check=True)
    for k, v in json.load(open(p)).items(): v["s"] = s; D[int(k)] = v
def lay(m):
    if "publicdomain/zero" not in D[m]["license"]: sys.exit(f"{m} không phải CC0")
    os.makedirs(os.path.join(T, "tho"), exist_ok=True); p = os.path.join(T, "tho", f"{m}.wav")
    if not os.path.exists(p): subprocess.run(["curl", "-sfL", "-o", p, f"{HF}clips/{D[m]['s']}/{m}.wav"], check=True)
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout; return np.frombuffer(r, np.float32).astype(float)
def ghi(ten, x):
    n = min(len(x) // 3, int(.002 * SR)); x = x - x.mean(); x[:n] *= np.linspace(0, 1, n); w = min(len(x), int(.12 * SR)); r = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, "valid").max()); x = x * min(.2 / (r + 1e-9), .95 / np.abs(x).max())
    with wave.open(os.path.join(RA, ten + ".wav"), "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((x * 32767).astype(np.int16).tobytes())
def cat(m, a, d, tan):
    x = lay(m)[int(a * SR):int((a + d) * SR)].copy(); k = min(len(x), int(tan * SR)); x[-k:] *= np.linspace(1, 0, k) ** 1.5; return x
def giai_dieu(ns, dai, tan=.3):
    o = np.zeros(int(dai * SR))
    for t, n, d, to in ns: x = cat(NOT[n], .03, d, min(tan, d * .8)) * to; x /= np.abs(x).max() / to; a = int(t * SR); b = min(len(o), a + len(x)); o[a:b] += x[:b - a]
    return o
os.makedirs(RA, exist_ok=True)
for k, (m, a, d, tan, _) in KHO.items(): ghi(k, cat(m, a, d, tan))
ghi("dung_roi", giai_dieu([(0, "g5", .5, .6), (.09, "c6", .6, .8), (.18, "g6", 1.1, .9)], 1.3, .8)); ghi("len_not", giai_dieu([(0, "c6", .6, .8), (.1, "c7", 1.0, .9)], 1.1, .8)); ghi("ken_buon", giai_dieu([(0, "d3", .21, .8), (.23, "c3", .21, .8), (.46, "a#2", .21, .8), (.69, "a2", .75, 1)], 1.45, .10))
GHEP = {"dung_roi": ("chuông gõ ba nốt, làm đúng", ("g5", "c6", "g6")), "len_not": ("chuông gõ hai nốt, tích xanh", ("c6", "c7")), "ken_buon": ("kèn trombone bốn nốt tụt xuống, cú lật hụt", ("d3", "c3", "a#2", "a2"))}
with open(os.path.join(RA, "NGUON.md"), "w", encoding="utf-8") as f:
    f.write("# Nguồn các tiếng trong kho\n\nTất cả là bản thu thật trên Freesound, lấy qua bộ dữ liệu FSD50K. Từng tiếng dưới đây đều mang giấy phép [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/): được dùng cho video bán hàng, không bắt buộc ghi tên. Vẫn ghi lại ở đây để tra khi cần.\n\n| Tên | Dùng khi | Bản gốc | Người thu |\n|---|---|---|---|\n")
    o = lambda m: f"[{D[m]['title'].replace('|', ' ')}](https://freesound.org/s/{m}/)"
    for k, v in KHO.items(): f.write(f"| {k} | {v[4]} | {o(v[0])} | {D[v[0]]['uploader']} |\n")
    for k, (d, ns) in GHEP.items(): f.write(f"| {k} | {d} | {', '.join(o(NOT[n]) for n in ns)} | {', '.join(sorted({D[NOT[n]]['uploader'] for n in ns}))} |\n")
print(len(KHO) + 3, "tiếng trong", RA)
