#!/usr/bin/env python3
"""Chấm điểm và xếp hạng sản phẩm, so với các lần quét trước để tính tốc độ bán.

  cham_diem.py san-pham.json [--so 10] [--lich-su lich-su.json] [--ra top.md] [--ngay 2026-12-22]

Chỉ cần Python 3.9+, không cần cài thêm gì.
"""
import argparse, datetime, difflib, json, re, sys, unicodedata
from pathlib import Path

TRONG_SO = {"bua": 25, "tang": 20, "tien": 20, "uy_tin": 15, "gia": 10, "doi_thu": 10}
TEN_COT = {"bua": "Dễ bựa", "tang": "Tăng", "tien": "Tiền", "uy_tin": "Uy tín", "gia": "Giá", "doi_thu": "Đối thủ"}
TRU_RUI_RO = {"thap": 0, "vua": 8, "cao": 20}


def so(v):
    """'1,2k' -> (1200, 100): giá trị và độ mịn của con số đang hiện."""
    if v is None or isinstance(v, bool):
        return None, None
    if isinstance(v, (int, float)):
        return float(v), 1
    s = re.sub(r"[\s+₫đ]", "", str(v).lower())
    m = re.fullmatch(r"([\d.,]+)(k|n|nghìn|ngàn|tr|triệu|m)?", s)
    if not m:
        return None, None
    c, dv = m.groups()
    if dv:
        c = c.replace(",", ".")
        if c.count(".") > 1 or c.startswith("."):
            return None, None
        nhan = 1000 if dv in ("k", "n", "nghìn", "ngàn") else 1_000_000
        le = len(c.split(".")[1]) if "." in c else 0
        return float(c) * nhan, nhan / 10 ** le
    c = re.sub(r"[.,]", "", c)
    return (float(c), 1) if c else (None, None)


def bac(v, moc):
    """moc giảm dần: [(ngưỡng, điểm), ...]; dưới ngưỡng cuối là 1 điểm."""
    return next((d for n, d in moc if v >= n), 1)


def khoa(ten):
    s = unicodedata.normalize("NFD", ten.lower().replace("đ", "d"))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def giong(a, b):
    """Tên trên màn hình hay bị cắt đuôi, nên so phần đầu trước."""
    n = min(len(a), len(b))
    if n >= 20 and a[:n] == b[:n]:
        return True
    return difflib.SequenceMatcher(None, a, b).ratio() >= .92


def cung_mon(p, q):
    s1, s2 = khoa(p.get("shop") or ""), khoa(q.get("shop") or "")
    return not (s1 and s2 and s1 != s2) and giong(khoa(p["ten"]), khoa(q["ten"]))


def diem_tang(p, cu, ngay):
    """Trả về (điểm hoặc None, lời giải thích)."""
    ban, min_nay = so(p.get("da_ban"))
    if ban is None:
        return None, "không thấy số đã bán"
    truoc = [q for q in cu if q.get("ban") is not None and cung_mon(p, q)
             and 1 <= (ngay - datetime.date.fromisoformat(q["ngay"])).days <= 14]
    if not truoc:
        return None, "lần đầu thấy, chưa có gì để so"
    q = max(truoc, key=lambda x: x["ngay"])
    so_ngay = (ngay - datetime.date.fromisoformat(q["ngay"])).days
    them, min_do = ban - q["ban"], max(min_nay, q.get("min", 1))
    if them < 0:
        return None, "số đã bán giảm so với lần trước, có thể đọc nhầm"
    if them < min_do and min_do > 1:
        return None, f"thêm chưa tới {min_do:.0f} đơn, số TikTok hiện quá tròn để đo"
    moi_ngay = them / so_ngay
    phan_tram = moi_ngay / max(q["ban"], 1) * 100
    d = (bac(moi_ngay, [(500, 10), (200, 9), (100, 8), (50, 7), (20, 5), (5, 3)])
         + bac(phan_tram, [(20, 10), (10, 9), (5, 8), (3, 6), (1, 4)])) / 2
    return d, f"thêm khoảng {moi_ngay:.0f} đơn/ngày trong {so_ngay} ngày"


def tinh(p, cu, ngay):
    gia, _ = so(p.get("gia"))
    tien, _ = so(p.get("hoa_hong_dong"))
    if tien is None and gia is not None and p.get("hoa_hong_pt") is not None:
        tien = gia * float(p["hoa_hong_pt"]) / 100
    ban, _ = so(p.get("da_ban"))
    d, thieu = {}, []

    def dat(k, v):
        d[k] = 5 if v is None else max(0, min(10, float(v)))
        if v is None:
            thieu.append(TEN_COT[k].lower())

    dat("bua", p.get("de_bua"))
    dat("doi_thu", p.get("doi_thu"))
    t, ghi_tang = diem_tang(p, cu, ngay)
    dat("tang", t)
    dat("tien", None if tien is None else bac(tien, [(40000, 10), (20000, 8), (10000, 6), (5000, 4), (2000, 2)]))
    dat("gia", None if gia is None else 5 if gia < 20000 else 8 if gia < 50000 else 10 if gia <= 200000
        else 6 if gia <= 400000 else 3)
    sao = p.get("danh_gia")
    phan = ([bac(float(sao), [(4.8, 10), (4.6, 8), (4.4, 6), (4.0, 3)])] if sao is not None else []) \
        + ([bac(ban, [(1000, 10), (300, 8), (100, 6), (20, 4)])] if ban is not None else [])
    dat("uy_tin", sum(phan) / len(phan) if phan else None)
    rui = p.get("rui_ro", "vua")
    tong = sum(d[k] * w / 10 for k, w in TRONG_SO.items()) - TRU_RUI_RO[rui]
    return {**p, "diem": d, "tong": round(max(tong, 0), 1), "thieu": thieu, "tien": tien, "gia_so": gia,
            "ghi_tang": ghi_tang}


def chon(ds, n, moi_nhom=3):
    """Lấy top, mỗi nhóm hàng tối đa 3 món; thiếu chỗ thì lấy thêm món bị gạt vì trùng nhóm."""
    ds = sorted(ds, key=lambda p: -p["tong"])
    lay, gat, dem = [], [], {}
    for p in ds:
        g = khoa(p.get("nhom") or "") or None
        if g and dem.get(g, 0) >= moi_nhom:
            gat.append(p)
        else:
            lay.append(p)
            dem[g] = dem.get(g, 0) + 1
    return sorted(lay[:n] + gat[:max(0, n - len(lay))], key=lambda p: -p["tong"])


def vnd(v):
    return "chưa rõ" if v is None else f"{v:,.0f}đ".replace(",", ".")


def o(s):
    return str(s).replace("|", "/").replace("\n", " ")


def viet(top, loai, trung, tong, ngay):
    r = [f"# Top {len(top)} sản phẩm ngày {ngay:%d/%m/%Y}", "",
         f"Đọc được {tong} sản phẩm, loại {len(loai)}, bỏ {trung} dòng trùng.", "",
         "| # | Sản phẩm | Giá | Hoa hồng/đơn | Điểm | " + " | ".join(TEN_COT.values()) + " | Rủi ro |",
         "|" + "---|" * (6 + len(TEN_COT))]
    for i, p in enumerate(top, 1):
        r.append(f"| {i} | {o(p['ten'])} | {vnd(p['gia_so'])} | {vnd(p['tien'])} | **{p['tong']}** | "
                 + " | ".join(f"{p['diem'][k]:g}" for k in TEN_COT) + f" | {p.get('rui_ro', 'vua')} |")
    r.append("")
    for i, p in enumerate(top, 1):
        r += [f"**{i}. {o(p['ten'])}**", f"- Ý tưởng bựa: {p.get('y_tuong') or 'chưa có'}",
              f"- Tốc độ bán: {p['ghi_tang']}", f"- Rủi ro: {p.get('ly_do_rui_ro') or 'không ghi'}"]
        if p["thieu"]:
            r.append(f"- Thiếu số liệu, tạm cho 5 điểm: {', '.join(p['thieu'])}")
        r += [f"- Ảnh gốc: {p.get('anh') or 'không ghi'}", ""]
    if loai:
        r += ["## Đã loại", ""] + [f"- {o(p['ten'])}: {p.get('ly_do_rui_ro') or 'không ghi lý do'}" for p in loai]
    return "\n".join(r) + "\n"


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("tep")
    a.add_argument("--so", type=int, default=10)
    a.add_argument("--lich-su", default="lich-su.json")
    a.add_argument("--ra", default="top.md")
    a.add_argument("--ngay", type=datetime.date.fromisoformat, default=datetime.date.today())
    a = a.parse_args()
    ds = json.loads(Path(a.tep).read_text(encoding="utf-8"))
    for p in ds:
        if not (p.get("ten") or "").strip():
            sys.exit("LỖI: có sản phẩm thiếu tên")
        if p.get("rui_ro", "vua") not in (*TRU_RUI_RO, "loai"):
            sys.exit(f"LỖI: rui_ro của '{p['ten']}' phải là thap, vua, cao hoặc loai")
    f = Path(a.lich_su)
    for t in (f, Path(a.ra)):
        t.parent.mkdir(parents=True, exist_ok=True)
    cu = json.loads(f.read_text(encoding="utf-8")) if f.exists() else []

    rieng = []
    for p in ds:      # ảnh cuộn chồng nhau nên một món hay xuất hiện hai lần
        if not any(cung_mon(p, q) for q in rieng):
            rieng.append(p)
    loai = [p for p in rieng if p.get("rui_ro") == "loai"]
    top = chon([tinh(p, cu, a.ngay) for p in rieng if p.get("rui_ro") != "loai"], a.so)
    Path(a.ra).write_text(viet(top, loai, len(ds) - len(rieng), len(rieng), a.ngay), encoding="utf-8")

    cu = [q for q in cu if q["ngay"] != a.ngay.isoformat() or not any(cung_mon(p, q) for p in rieng)]
    for p in rieng:
        ban, mn = so(p.get("da_ban"))
        cu.append({"ngay": a.ngay.isoformat(), "ten": p["ten"], "shop": p.get("shop"), "ban": ban, "min": mn or 1})
    f.write_text(json.dumps(cu, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Đã ghi {a.ra} ({len(top)} món) và cập nhật {f}")
    if len(top) < a.so:
        print(f"Chỉ có {len(top)} món đủ điều kiện, chưa đủ {a.so}. Quét thêm, đừng bịa cho đủ.")


if __name__ == "__main__":
    main()
