#!/usr/bin/env python3
"""Soát kịch bản trước khi thu giọng: có ích chưa, nói tự nhiên chưa, dài bao nhiêu. lam-video.py tự gọi; chạy riêng: python scripts/soat_kich_ban.py THU_MUC

Mỗi câu trong script.json khai thêm "viec" ở phần tử thứ ba, ví dụ ["B", "Cầm đầu cắm mà rút.", {"viec": "meo"}]:
  hook, vi_sao (nguyên nhân), tu_kiem (tự kiểm tra ở nhà), meo (làm được liền, khỏi mua), san_pham, cach_dung, gioi_han (không hợp với ai, không làm được gì), cuoi (câu bật cười), keu_goi
Máy chỉ đếm và nhắc. Câu có hay, thông tin có đúng hay không thì phải tự đọc lại."""
import json, re, sys
from pathlib import Path
CO_ICH = {"vi_sao", "tu_kiem", "meo", "cach_dung", "gioi_han"}; VIEC = CO_ICH | {"hook", "san_pham", "cuoi", "keu_goi"}
NOI_NHANH = 3.9      # chữ mỗi giây khi đang nói, đo trên giọng thu thử của ví dụ 15 ở tốc độ 1x
SACH_VO = {"sử dụng": "xài, dùng", "tuy nhiên": "mà, nhưng", "do đó": "nên", "vì vậy": "nên", "bên cạnh đó": "bỏ, hoặc \"còn\"", "ngoài ra": "còn, với lại", "đồng thời": "bỏ", "nhằm": "để", "giúp hỗ trợ": "nói thẳng nó làm gì", "tối ưu": "nói cụ thể tốt hơn chỗ nào",
           "hiệu quả": "nói cụ thể: hết dính, đỡ trầy", "đảm bảo": "bỏ", "tình trạng": "bỏ", "gây ra": "làm", "nguyên nhân": "tại", "người dùng": "mình, bạn", "sản phẩm này": "gọi tên món đồ, hoặc \"cái này\"", "được thiết kế": "bỏ", "công nghệ": "nói nó làm được gì", "theo nghiên cứu": "đưa nguồn lên nhãn chữ",
           "bạn có biết": "vô thẳng chuyện", "đầu tiên": "một, trước hết", "thực ra": "bỏ", "tiến hành": "bỏ", "thường xuyên": "hoài, hay", "khắc phục": "sửa, hết", "vô cùng": "dữ lắm, bỏ"}
NOI = re.compile(r"(?<!\w)(nên|mà|tại|vậy|còn|nhưng|để|thì|hèn chi|rồi|hả|chứ|ừ|đừng|ủa|trời)(?!\w)", re.I)
def soat(d):
    d = Path(d); sc = json.loads((d / "script.json").read_text(encoding="utf-8")); cau = [(i, j, x[0], x[1], x[2] if len(x) > 2 else {}) for i, c in enumerate(sc) for j, x in enumerate(c)]
    dem = lambda s: len(s.split()); tong = sum(dem(c[3]) for c in cau); nhac = []; giay = tong / NOI_NHANH + .16 * (len(cau) - len(sc)) + .18 * len(sc) + .9
    print(f"{len(cau)} câu, {tong} chữ, khoảng {giay:.0f} giây khi chưa tính khoảng dừng diễn.")
    if giay > 58: nhac.append("Dài quá, còn phải chừa 2 đến 4 giây cho khoảng dừng. Bỏ câu ít có ích nhất.")
    if tong < 150: nhac.append("Dưới 150 chữ: thường là thiếu thông tin có ích, hoặc câu cụt quá.")
    for i, j, _, s, o in cau:
        v = [k for k in SACH_VO if re.search(r"(?<!\w)" + k + r"(?!\w)", s.lower())]
        for k in v: nhac.append(f"Cảnh {i} câu {j}: \"{k}\" nghe như sách. Đổi thành: {SACH_VO[k]}.")
        for ve in re.split(r"[,.?!:]+", s):
            if dem(ve) > 13: nhac.append(f"Cảnh {i} câu {j}: một hơi {dem(ve)} chữ, khó đọc: \"{ve.strip()}\"")
        if re.search(r"\d", s) and o.get("viec") != "san_pham" and not o.get("nguon"): nhac.append(f"Cảnh {i} câu {j} có con số, chưa khai \"nguon\".")
    cut = sum(dem(c[3]) < 5 for c in cau)
    if cut > len(cau) * .3: nhac.append(f"{cut} trên {len(cau)} câu dưới 5 chữ: nghe giật cục như khẩu hiệu, nối lại cho giống người nói chuyện.")
    noi = sum(bool(NOI.search(c[3])) for c in cau)
    if noi < len(cau) * .5: nhac.append(f"Chỉ {noi} trên {len(cau)} câu có chữ nối (tại, nên, mà, vậy, còn...). Đọc liền sẽ rời rạc.")
    khai = [o.get("viec") for *_, o in cau]; sai = {k for k in khai if k} - VIEC
    if sai: nhac.append(f"\"viec\" không có trong danh sách: {', '.join(sorted(sai))}")
    if None in khai: nhac.append(f"{khai.count(None)} câu chưa khai \"viec\". Không nói được câu đó để làm gì thì bỏ câu đó.")
    else:
        ich = sum(dem(c[3]) for c in cau if c[4]["viec"] in CO_ICH) / tong; print(f"Phần có ích cho người coi: {ich:.0%} số chữ.")
        if ich < .45: nhac.append("Phần có ích dưới 45%. Bớt câu đùa hoặc câu khoe hàng, thêm mẹo hay cách tự kiểm tra.")
        for v, ly in (("vi_sao", "chưa nói vì sao bị vậy"), ("meo", "chưa có mẹo nào làm được mà khỏi mua hàng"), ("cach_dung", "chưa có cách dùng"), ("gioi_han", "chưa nói món này không hợp với ai hay không làm được gì")):
            if v not in khai: nhac.append(f"Thiếu \"{v}\": {ly}.")
        if "san_pham" in khai:
            vt = sum(dem(c[3]) for c in cau[:khai.index("san_pham")]) / tong; print(f"Bắt đầu nói tới món hàng ở khoảng {vt:.0%} video.")
            if not .38 <= vt <= .66: nhac.append("Nên giới thiệu món hàng ở khoảng 40 đến 65% video, sau khi người coi đã hiểu vì sao cần.")
    if not (d / "nghien-cuu.md").exists(): nhac.append("Chưa có nghien-cuu.md trong thư mục video (xem nghien-cuu-san-pham.md).")
    print("\n".join("NHẮC  " + x for x in nhac) or "Không có gì phải nhắc."); return nhac
if __name__ == "__main__": soat(sys.argv[1])
