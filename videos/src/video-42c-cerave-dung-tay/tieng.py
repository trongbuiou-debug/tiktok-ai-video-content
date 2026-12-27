DIEN = ("vut_ngan", "bop2", "tach", "chuong_gio")
NHAC = {0: "bua", 1: "vui", 2: "cang", 3: "cang", 4: "bua", 5: "vui", 6: "vui", 7: "vui", 8: "vui", 9: "bua", 10: "vui"}
TIENG = [(0, 0, 0, "chit", 1.0), (0, 0, .35, "chit", .9), (0, 0, .9, "chit", .8), (0, 0, "tưởng", "vut2", .7), (0, 0, "sạch", "ben", .6), (0, 0, "thành", "gion", .9), (0, 0, "sập", "bich_nang", .9), (0, 0, "đó", "giat_minh", .7),
 (1, 0, -.1, "trong_don", .8), (1, 0, .3, "bich", .7), (1, 0, .6, "bich", .6), (1, 0, "tường", "bop", .6), (1, 0, "Tế", "vut_cao", .7), (1, 0, "gạch", "dung_roi", .8), (1, 0, "chất", "phet", .8), (1, 0, "hồ", "phet", .7), (1, 0, "trét", "ding", .6),
 (2, 0, -.05, "giay", .7), (2, 0, "bụi", "bong_bong", .8), (2, 0, "Kêu", "coi", .8), (2, 0, "chà", "trong_don", .9), (2, 0, "đây", "dam_dong_o", .7),
 (3, 0, -.05, "rac", 1.0), (3, 0, "tụi", "rac", .8), (3, 0, "cạy", "gion", .9), (3, 0, "hồ", "bung_tay2", .8), (3, 0, "rồi", "giat_minh", .7),
 (4, 0, -.05, "xe_giay", .7), (4, 0, "mất", "ly", .8), (4, 0, "căng", "bich", .9), (4, 0, "khô", "bich", .9), (4, 0, "rát", "bich", .9), (4, 0, "Kít", "chit", 1.0), (4, 0, ("Kít", .35), "chit", .8), (4, 0, "vậy", "tho_dai", .7),
 (5, 0, -.15, "vut", .7), (5, 0, "đội", "bat_nay", .7), (5, 0, "Sữa", "ken_buon" if False else "no_tram", .9), (5, 0, "mặt", "chum_choe", .8), (5, 0, "thường", "lap_lanh", .7), (5, 0, "dầu", "vo_tay", .8),
 (6, 0, -.05, "vut_cao", .8), (6, 0, "đầu", "bop", .7), (6, 0, "nước", "ly", .8), (6, 0, ("nước", .9), "phet", .7), (6, 0, "ôm", "bong_no", .7), (6, 0, "rồi", "bong_bong", .8), (6, 0, "trôi", "nem", .9),
 (7, 0, -.05, "vut2", .7), (7, 0, "ghi", "tach", .6), (7, 0, "ba", "dung_roi", .8), (7, 0, "cũng", "bung_tay", .7), (7, 0, "hồ", "phet", .8), (7, 0, "tường", "len_not", .7),
 (8, 0, -.05, "bop", .7), (8, 0, "ấm", "bong_bong", .6), (8, 0, "xoa", "bop2", .7), (8, 0, "xả", "ly", .8), (8, 0, "thấm", "giay", .7), (8, 0, "Sáng", "ga" if False else "chuong_ban", .8), (8, 0, "tối", "de", .8),
 (9, 0, -.05, "vut_hoat_hinh", .8), (9, 0, "mụn", "bong_bong", .6), (9, 1, "Rửa", "xuoc_dia", .7), (9, 1, "sập", "bich_nang", 1.0), (9, 1, ("sập", .3), "rac", .9), (9, 1, "Mụn", "vut", .7), (9, 1, "sĩ", "ding", .8), (9, 1, "liễu", "len_not", .6),
 (10, 0, -.05, "vut_ngan", .7), (10, 0, "giỏ", "tien", 1.0), (10, 0, "trái", "xu", .6), (10, 0, "kít", "chit", .9), (10, 0, "êm", "chuong_gio", .8), (10, 0, ("cuoi", .15), "cuoi_be", .7), (10, 0, ("cuoi", .5), "vut_cao", .7)]
def _co(i, j, m): m = m[0] if isinstance(m, tuple) else m; return j < len(SCRIPT[i]) and (not isinstance(m, str) or m == "cuoi" or any(_s(w) == _s(m) for w in SCRIPT[i][j][1].split()))
TIENG = [(K[i], *q) for i, *q in TIENG if i in K and _co(K[i], q[0], q[1])] + [(0, 0, 0, 'coi', 1.0), (0, 0, 'tay', 'giat_minh', 0.8), (0, 0, 'nghe', 'chit', 0.8), (0, 0, 'kít', 'chit', 1.0), (0, 0, ('kít', 0.3), 'chit', 0.9), (0, 0, 'da', 'gion', 1.0), (0, 0, 'kêu', 'bich_nang', 0.9), (0, 0, 'cứu', 'rac', 0.9), (0, 0, 'đó', 'ben', 0.7), (1, 0, 'liền', 'trong_don', 0.7)]
NHAC = {**{K[i]: v for i, v in NHAC.items() if i in K}, **{0: 'bua'}}; NEN_TIENG = {**{K[i]: v for i, v in globals().get("NEN_TIENG", {}).items() if i in K}, **{}}
