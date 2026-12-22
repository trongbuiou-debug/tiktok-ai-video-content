#!/usr/bin/env python3
"""Lọc từ nhạy cảm trước khi thu giọng và dựng. lam-video.py tự gọi; chạy riêng: python scripts/loc_tu.py THU_MUC

Quét lời thoại (script.json) và mọi chữ trong canh.py. Từ nhóm CẤM thì dừng, từ nhóm NHẮC thì chỉ báo để cân nhắc.
Tổng hợp từ các danh sách do blog bán hàng công bố (GHN 03/2026, Sapo 06/2025, CellphoneS 09/2024) và góp ý người dùng.
TikTok không công bố một danh sách từ chính thức, nên lọc sạch vẫn không bảo đảm không bị gắn cờ."""
import ast, json, re, sys, unicodedata
from pathlib import Path
CAM = {
 "hở hang, gợi dục": "cởi, cởi đồ, cởi áo, ở trần, trần truồng, truồng, khỏa thân, lõa thể, lột đồ, lột áo, không mặc gì, hở hang, gợi cảm, khêu gợi, sexy, mại dâm, làm tình, tình dục, dâm",
 "chết chóc, thương tích": "chết, chết cha, chết mẹ, chết tiệt, giết, tự tử, tự sát, tử vong, qua đời, chôn, đám ma, quan tài, máu, máu me, đâm, chém, sát hại, xác chết, bất tử, xử tử, đi chầu ông bà, hết cứu, nhát ma, con ma, hù ma, tự làm hại",
 "bạo lực, vũ khí, chất cấm, cờ bạc": "bạo lực, đánh đập, đánh nhau, súng, bắn, lựu đạn, bom, ma túy, hút hít, cần sa, đánh bạc, cờ bạc, cá độ, trộm cắp, lừa đảo, lừa gạt",
 "xúc phạm": "ngu, đồ ngu, óc chó, đồ điên, con béo, con lùn, xấu hoắc, nhà quê, nghèo rớt, thất học, mọi rợ, não cá vàng",
 "khẳng định quá mức": "tuyệt đối, tốt nhất, số một, số 1, duy nhất, độc nhất, vĩnh viễn, hoàn toàn, trọn đời, 100%, cam kết, chắc chắn hiệu quả, hiệu quả nhất, rẻ nhất, rẻ vô địch, giảm giá sốc, cháy hàng, chữa khỏi, trị dứt điểm, đặc trị, trị bệnh, khỏi bệnh",
 "nền tảng khác, liên hệ riêng": "zalo, da lô, facebook, fb, instagram, insta, telegram, threads, youtube, shopee, lazada, tiki, google, inbox, sđt, số điện thoại, chuyển khoản",
 "thương hiệu lớn": "iphone, ai phôn, apple, samsung, nike, adidas, gucci, dior, chanel, hermès, louis vuitton",
}
NHAC = "đánh, ma, hôn, bệnh, thuốc, đau, cứu, nổ, gãy, tát, miễn phí, tặng, bảo hành, chính hãng, tiktok, liên hệ, sốc, khùng, điên"
def _tach(s): return [x.strip() for x in s.split(",")]
def _co(tu, van): return re.search(r"(?<!\w)" + re.escape(tu) + r"(?!\w)", van) is not None
def soi(van):
    """Trả về (danh sách (nhóm, từ) bị cấm, danh sách từ cần cân nhắc)."""
    v = re.sub(r"\s+", " ", unicodedata.normalize("NFC", van).lower())
    return [(n, t) for n, ds in CAM.items() for t in _tach(ds) if _co(t, v)], [t for t in _tach(NHAC) if _co(t, v)]
def quet(d):
    d = Path(d); cho = []
    for i, c in enumerate(json.loads((d / "script.json").read_text(encoding="utf-8"))):
        for j, x in enumerate(c): cho.append((f"cảnh {i} câu {j}", x[1] + " / " + (x[2] if len(x) > 2 else {}).get("doc", "")))
    if (d / "canh.py").exists():
        cay = ast.parse((d / "canh.py").read_text(encoding="utf-8")); bo = {id(cay.body[0].value)} if ast.get_docstring(cay) else set()
        cho += [(f"canh.py dòng {n.lineno}", n.value) for n in ast.walk(cay) if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in bo and not re.fullmatch(r"[a-z0-9_]*", n.value)]
    loi = 0
    for o, v in cho:
        cam, nhac = soi(v)
        for n, t in cam: loi += 1; print(f"CẤM   {o}: \"{t}\" ({n}) trong: {v.strip(' /')}")
        if nhac and not cam: print(f"NHẮC  {o}: {', '.join(nhac)} trong: {v.strip(' /')}")
    return loi
if __name__ == "__main__":
    n = quet(sys.argv[1]); print(f"{n} chỗ phải sửa." if n else "Không có từ trong danh sách cấm."); sys.exit(1 if n else 0)
