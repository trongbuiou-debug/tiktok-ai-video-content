DIEN = ("vut_ngan", "tach", "bop2", "chit")
NHAC = {0: "cang", 1: "cang", 2: "bua", 3: "bua", 4: "bua", 5: "vui", 6: "vui", 7: "vui", 8: "bua", 9: "vui"}
NEN_TIENG = {0: ("nen_de", .5), 4: ("nen_de", .5)}
TIENG = [(0, 0, 0, "giat_minh", 1.0), (0, 0, "gì", "ben", .7), (0, 0, "trong", "vut_hoat_hinh", .8), (0, 0, "vậy", "no_tram", .6), (0, 1, "Mặt", "bop", .8), (0, 1, "đó", "cuoi_khuc_khich", .7), (0, 1, "đêm", "de", .7),
 (1, 0, -.08, "giay", .8), (1, 0, "rọi", "tach", .9), (1, 0, "xuống", "vut2", .7), (1, 0, "hốc", "bich", .8), (1, 0, "tối", "tho_dai", .6), (1, 0, "gấu", "trong_don", .9), (1, 0, "trúc", "bat_nay", .7),
 (2, 0, 0, "gion", .7), (2, 0, "hột", "rac", .7), (2, 0, "trong", "vut", .7), (2, 0, "đói", "rong_ga", .8), (2, 0, "Chui", "vut_cao", .9), (2, 0, "coi", "bong_no", .7),
 (3, 0, 0, "bong_bong", .8), (3, 0, "hứng", "ly", .7), (3, 0, "sáng", "chuong_gio", .7), (3, 0, "tô", "bop2", .6), (3, 0, "Thiếu", "xuoc_dia", .7), (3, 0, "đại", "chit", .9), (3, 0, ("đại", .25), "phet", .7), (3, 0, "nó", "nem", .5),
 (4, 0, -.05, "xe_giay", .8), (4, 0, "bật", "tach", .9), (4, 0, "flash", "vit", .9), (4, 1, "Đèn", "chup", .6), (4, 1, "sau", "vai2", .7), (4, 1, "lưng", "bich_nang", .7), (4, 1, "ông", "tho_dai", .6),
 (5, 0, 0, "vut2", .6), (5, 0, "trước", "vut_ngan", .7), (5, 0, ("kẹp", -.25), "dung_roi", .8), (5, 0, "kẹp", "no_tram", 1.0), (5, 0, "điện", "chum_choe", .8), (5, 0, "nè", "vo_tay", .8),
 (6, 0, 0, "lap_lanh", .8), (6, 0, "lấp", "vut", .7), (6, 0, "đen", "ding", .8), (6, 0, "Mấy", "bop", .7), (6, 0, "kia", "bong_bong", .7), (6, 0, "no", "len_not", .8), (6, 0, "màu", "cuoi_be", .7),
 (7, 0, -.05, "giay", .8), (7, 0, "mép", "dung_roi", .7), (7, 0, "bấm", "tach", 1.0), (7, 0, "chỉnh", "vut_cao", .7), (7, 0, "mắt", "ding", .6), (7, 0, "Hết", "ben", .7), (7, 0, "sạc", "len_not", .7),
 (8, 0, -.05, "dam_dong_o", .7), (8, 0, "lớp", "vo_tay", .6), (8, 1, "Đèn", "xuoc_dia", .8), (8, 1, "gần", "bop2", .7), (8, 1, "Đừng", "giat_minh", .7), (8, 1, "thẳng", "bich", .8), (8, 1, "lâu", "chuong_ban", .6),
 (9, 0, -.05, "vut", .6), (9, 0, "giỏ", "tien", 1.0), (9, 0, "trái", "xu", .6), (9, 0, "Selfie", "chup", .9), (9, 0, "người", "ding", .8), (9, 0, "gấu", "trong_don", .8), (9, 0, ("cuoi", .3), "vut_cao", .8)]
def _co(i, j, m): m = m[0] if isinstance(m, tuple) else m; return j < len(SCRIPT[i]) and (not isinstance(m, str) or m == "cuoi" or any(_s(w) == _s(m) for w in SCRIPT[i][j][1].split()))
TIENG = [(K[i], *q) for i, *q in TIENG if i in K and _co(K[i], q[0], q[1])] + [(0, 0, 0, 'chup', 1.0), (0, 0, 'mặt', 'vut2', 0.7), (0, 0, 'hai', 'chum_choe', 0.8), (0, 0, 'phận', 'no_tram', 0.7), (0, 1, 'Á', 'giat_minh', 1.0), (0, 1, 'bên', 'vut_hoat_hinh', 0.8), (0, 1, 'gấu', 'trong_don', 0.9), (0, 1, 'trúc', 'bat_nay', 0.7), (1, 0, 'thiếu', 'bop', 0.7), (5, 0, 0, 'bong_bong', 0.8), (5, 0, 'no', 'len_not', 0.8), (5, 0, 'tô', 'phet', 0.7), (5, 0, 'màu', 'lap_lanh', 0.8), (5, 0, 'liền', 'cuoi_be', 0.7)]
NHAC = {**{K[i]: v for i, v in NHAC.items() if i in K}, **{0: 'bua', 5: 'vui'}}; NEN_TIENG = {**{K[i]: v for i, v in globals().get("NEN_TIENG", {}).items() if i in K}, **{}}
