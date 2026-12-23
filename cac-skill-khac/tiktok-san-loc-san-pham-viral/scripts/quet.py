#!/usr/bin/env python3
"""Chụp danh sách sản phẩm affiliate trên iPhone để Claude đọc và chấm điểm.

  quet.py thu            chụp 1 ảnh có lưới tọa độ, dùng để kiểm tra kết nối và dò chỗ bấm
  quet.py quet           đi theo cau-hinh.json, cuộn và chụp
  quet.py video TEP.mp4  tách ảnh từ video quay màn hình (không điều khiển iPhone)

Điều khiển iPhone bằng mobilecli (mặc định) hoặc Appium, chọn ở "cach" trong cau-hinh.json.
Chỉ mở app, bấm theo đường đi đã khai, cuộn và chụp. Không thêm giỏ, không mua, không đăng.
"""
import argparse, base64, datetime, io, json, os, re, shutil, subprocess, sys, tempfile, time
import unicodedata, urllib.error, urllib.request
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageStat

GOC = Path(__file__).resolve().parent.parent
MAY_CHU = os.environ.get("APPIUM_URL", "http://127.0.0.1:4723")
TIKTOK = ["com.ss.iphone.ugc.Trill", "com.zhiliaoapp.musically"]
TOI_DA = 40          # tổng số màn chụp mỗi lần chạy
CAM_BAM = ("them", "mua", "dat hang", "thanh toan", "dang bai", "gui", "xoa", "theo doi",
           "rut tien", "yeu cau", "add", "buy", "checkout", "post", "send", "delete", "follow", "withdraw")
XAC_MINH = ("xác minh", "captcha", "kéo thanh trượt", "verify")


class Loi(Exception):
    pass


def khong_dau(s):
    s = unicodedata.normalize("NFD", s.lower().replace("đ", "d"))
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


# ---------- cách 1: mobilecli ----------
class MayMobilecli:
    def __init__(self, ch):
        self.udid = ch["udid"]
        self.tep = os.environ.get("MOBILECLI") or str(GOC / "node_modules/.bin/mobilecli")
        if not Path(self.tep).exists():
            raise Loi("Chưa cài mobilecli. Chạy ./scripts/cai-dat.sh")
        print("Đang nối iPhone...")
        co = (self.js("device", "info").get("device") or {}).get("screenSize") or {}
        self.rong, self.cao = co.get("width"), co.get("height")
        if not (self.rong and self.cao):
            raise Loi("Không đọc được cỡ màn hình. Kiểm tra app trợ lý bằng ./scripts/cai-tro-ly.sh")
        if not self.cac_chu():
            raise Loi("Không đọc được màn hình. iPhone đang khóa hoặc tắt màn, mở khóa rồi chạy lại.")

    def chay(self, *ts):
        try:
            r = subprocess.run([self.tep, *ts, "--device", self.udid], capture_output=True, text=True, timeout=120)
        except subprocess.TimeoutExpired:
            raise Loi(f"mobilecli không trả lời khi chạy: {' '.join(ts[:2])}") from None
        if r.returncode:
            raise Loi(f"mobilecli {' '.join(ts[:2])}: {(r.stderr or r.stdout).strip()[-400:]}")
        return r.stdout

    def js(self, *ts):
        try:
            return json.loads(self.chay(*ts)).get("data") or {}
        except ValueError:
            raise Loi(f"mobilecli trả lời lạ khi chạy: {' '.join(ts[:2])}") from None

    def chup(self):
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "man.png"
            self.chay("screenshot", "--format", "png", "--output", str(f))
            with Image.open(f) as im:
                return im.convert("RGB")

    def bam(self, tx, ty):
        self.chay("io", "tap", f"{round(tx * self.rong)},{round(ty * self.cao)}")

    def cuon(self):
        # Kéo chậm và ngắn hơn nửa màn để danh sách có trôi theo đà cũng không sót sản phẩm.
        x = round(self.rong * .5)
        self.chay("io", "drag", f"{x},{round(self.cao * .75)},{x},{round(self.cao * .33)}", "--duration", "1000")

    def cac_chu(self):
        """Mọi chữ đang nằm trong màn hình, kèm khung của nó."""
        ra, cho = [], list(self.js("dump", "ui").get("elements") or [])
        while cho:
            e = cho.pop()
            cho += e.get("children") or []
            k = e.get("rect") or {}
            chu = " ".join(str(e[c]) for c in ("label", "text", "name", "value") if e.get(c))
            if chu and k.get("width") and k.get("height"):
                x, y = k["x"] + k["width"] / 2, k["y"] + k["height"] / 2
                if 0 < x < self.rong and 0 < y < self.cao:
                    ra.append((k["width"] * k["height"], khong_dau(chu), x, y))
        return ra

    def bam_chu(self, chu):
        het = time.time() + 10
        while True:
            hop = [c for c in self.cac_chu() if khong_dau(chu) in c[1]]
            if hop:
                _, _, x, y = min(hop)      # khung nhỏ nhất là chính cái nút, không phải khối bao ngoài
                self.chay("io", "tap", f"{round(x)},{round(y)}")
                return
            if time.time() >= het:
                raise Loi(f"Không thấy chữ '{chu}' trên màn hình")
            time.sleep(1)

    def dang_xac_minh(self):
        try:
            return any(khong_dau(x) in c[1] for c in self.cac_chu() for x in XAC_MINH)
        except Loi:
            return False

    def app_dang_mo(self):
        return self.js("apps", "foreground").get("packageName")

    def co_app(self, b):
        return b in self.chay("apps", "list")

    def mo_lai(self, b):
        try:
            self.chay("apps", "terminate", b)
        except Loi:
            pass       # app chưa mở thì không có gì để tắt
        self.chay("apps", "launch", b)

    def dong(self):
        pass


# ---------- cách 2: Appium ----------
def goi(cach, duong, du_lieu=None, cho=90):
    than = None if du_lieu is None else json.dumps(du_lieu).encode()
    yc = urllib.request.Request(MAY_CHU + duong, data=than, method=cach,
                                headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(yc, timeout=cho) as r:
            return json.load(r).get("value")
    except urllib.error.HTTPError as e:
        try:
            ly_do = json.load(e)["value"]["message"]
        except Exception:
            ly_do = str(e)
        raise Loi(ly_do) from None
    except OSError as e:
        raise Loi(f"Không nối được Appium: {e}") from None


def mo_appium():
    """Trả về tiến trình đã mở, hoặc None nếu Appium đang chạy sẵn."""
    try:
        goi("GET", "/status", cho=3)
        return None
    except Loi:
        pass
    lenh = GOC / "node_modules/.bin/appium"
    if not lenh.exists():
        raise Loi("Chưa cài Appium. Chạy ./scripts/cai-dat.sh appium")
    (GOC / "ket-qua").mkdir(exist_ok=True)
    nhat_ky = open(GOC / "ket-qua/appium.log", "w")
    p = subprocess.Popen([str(lenh), "--address", "127.0.0.1", "--port", "4723"], stdout=nhat_ky,
                         stderr=subprocess.STDOUT, env={**os.environ, "APPIUM_HOME": str(GOC / ".appium")})
    for _ in range(60):
        if p.poll() is not None:
            break
        try:
            goi("GET", "/status", cho=3)
            return p
        except Loi:
            time.sleep(1)
    p.terminate()
    raise Loi("Appium không khởi động được. Xem ket-qua/appium.log")


class MayAppium:
    def __init__(self, ch):
        kn = {"platformName": "iOS", "appium:automationName": "XCUITest", "appium:udid": ch["udid"],
              "appium:noReset": True, "appium:newCommandTimeout": 300,
              "appium:wdaLaunchTimeout": 300000, "appium:waitForIdleTimeout": 0,
              "appium:allowProvisioningDeviceRegistration": True}
        if ch.get("team_id"):
            kn["appium:xcodeOrgId"] = ch["team_id"]
            kn["appium:xcodeSigningId"] = "Apple Development"
        print("Đang nối iPhone, lần đầu có thể mất vài phút...")
        self.id = goi("POST", "/session", {"capabilities": {"alwaysMatch": kn, "firstMatch": [{}]}}, 900)["sessionId"]
        try:
            if self.lenh("isLocked"):
                raise Loi("iPhone đang khóa. Mở khóa rồi chạy lại (script không nhập mật mã).")
            r = goi("GET", f"/session/{self.id}/window/rect")
            self.rong, self.cao = r["width"], r["height"]
        except BaseException:
            self.dong()
            raise

    def lenh(self, ten, **ts):
        return goi("POST", f"/session/{self.id}/execute/sync", {"script": "mobile: " + ten, "args": [ts]})

    def chup(self):
        d = base64.b64decode(goi("GET", f"/session/{self.id}/screenshot"))
        return Image.open(io.BytesIO(d)).convert("RGB")

    def _tay(self, buoc):
        goi("POST", f"/session/{self.id}/actions", {"actions": [
            {"type": "pointer", "id": "tay", "parameters": {"pointerType": "touch"}, "actions": buoc}]})

    def bam(self, tx, ty):
        self._tay([{"type": "pointerMove", "duration": 0, "x": round(tx * self.rong), "y": round(ty * self.cao)},
                   {"type": "pointerDown", "button": 0}, {"type": "pause", "duration": 80},
                   {"type": "pointerUp", "button": 0}])

    def cuon(self):
        x = round(self.rong * .5)
        # Giữ tay lại cuối đường vuốt để danh sách không trôi theo đà, khỏi sót sản phẩm.
        self._tay([{"type": "pointerMove", "duration": 0, "x": x, "y": round(self.cao * .78)},
                   {"type": "pointerDown", "button": 0},
                   {"type": "pointerMove", "duration": 700, "x": x, "y": round(self.cao * .28)},
                   {"type": "pause", "duration": 300}, {"type": "pointerUp", "button": 0}])

    def tim_chu(self, chu, cho=0):
        """Id phần tử đang hiện có chứa chữ này, hoặc None."""
        s = chu.replace("\\", "\\\\").replace("'", "\\'")
        dk = f"visible == 1 AND (label CONTAINS[cd] '{s}' OR name CONTAINS[cd] '{s}')"
        het = time.time() + cho
        while True:
            ds = goi("POST", f"/session/{self.id}/elements", {"using": "-ios predicate string", "value": dk})
            if ds:
                return list(ds[-1].values())[0]   # phần tử cuối thường là lớp trong cùng
            if time.time() >= het:
                return None
            time.sleep(1)

    def bam_chu(self, chu):
        pt = self.tim_chu(chu, 10)
        if not pt:
            raise Loi(f"Không thấy chữ '{chu}' trên màn hình")
        goi("POST", f"/session/{self.id}/element/{pt}/click", {})

    def dang_xac_minh(self):
        try:
            return any(self.tim_chu(c) for c in XAC_MINH)
        except Loi:
            return False   # màn hình quá nặng, không đọc được chữ; Claude sẽ thấy khi xem ảnh

    def app_dang_mo(self):
        return self.lenh("activeAppInfo").get("bundleId")

    def co_app(self, b):
        return self.lenh("isAppInstalled", bundleId=b)

    def mo_lai(self, b):
        self.lenh("terminateApp", bundleId=b)
        self.lenh("activateApp", bundleId=b)

    def dong(self):
        try:
            goi("DELETE", f"/session/{self.id}", cho=30)
        except Loi:
            pass


# ---------- ảnh ----------
def nho(im):
    """Bản xám nhỏ để so hai màn hình, bỏ thanh giờ trên và thanh nút dưới."""
    w, h = im.size
    return im.crop((0, int(h * .12), w, int(h * .9))).convert("L").resize((48, 80))


def khac(a, b):
    return ImageStat.Stat(ImageChops.difference(a, b)).mean[0]


def ghep(tep_anh, thu_muc, moi_to=3, rong=560):
    """Ghép 3 màn một tờ để Claude đọc nhanh, mỗi màn ghi tên tệp gốc."""
    ra = []
    for i in range(0, len(tep_anh), moi_to):
        nhom = []
        for t in tep_anh[i:i + moi_to]:
            with Image.open(t) as im:
                nhom.append((t.stem, im.convert("RGB").resize((rong, round(im.height * rong / im.width)))))
        to = Image.new("RGB", ((rong + 12) * len(nhom), max(x.height for _, x in nhom) + 24), "white")
        ve = ImageDraw.Draw(to)
        for k, (ten, im) in enumerate(nhom):
            to.paste(im, (k * (rong + 12), 24))
            ve.text((k * (rong + 12) + 4, 6), ten, fill="red")
        f = thu_muc / f"to_{len(ra) + 1:02d}.jpg"
        to.save(f, quality=88)
        ra.append(f)
    return ra


def thu_muc_moi():
    d = GOC / "ket-qua" / datetime.datetime.now().strftime("%Y-%m-%d_%H%M%S")
    (d / "anh").mkdir(parents=True)
    return d


def xong(d, anh):
    if not anh:
        raise Loi("Không chụp được màn nào.")
    to = ghep(anh, d)
    print(f"Xong: {len(anh)} màn, {len(to)} tờ ghép ở {d}")
    print("Đưa các tệp to_*.jpg cho Claude và nói: chấm điểm sản phẩm hôm nay.")


# ---------- lệnh ----------
def kiem_cau_hinh(ch):
    if not ch.get("nguon"):
        raise Loi("cau-hinh.json chưa có nguồn nào.")
    for n in ch["nguon"]:
        if not re.fullmatch(r"[a-z0-9-]+", n.get("ten", "")):
            raise Loi("Tên nguồn chỉ dùng chữ thường không dấu, số và gạch nối.")
        for b in n.get("duong_di", []):
            if len(b) != 1 or next(iter(b)) not in ("cham_chu", "cham_toado", "cho"):
                raise Loi(f"Bước không hiểu: {b}")
            chu = khong_dau(str(b.get("cham_chu", "")))
            if any(re.search(rf"\b{c}\b", chu) for c in CAM_BAM):
                raise Loi(f"Không bấm nút '{b['cham_chu']}'. Script chỉ xem, không thêm, mua hay đăng.")
            if "cham_toado" in b and not (len(b["cham_toado"]) == 2 and all(0 < v < 1 for v in b["cham_toado"])):
                raise Loi("cham_toado là hai số từ 0 đến 1, ví dụ [0.9, 0.95]")


def mo_tiktok(m, ch):
    for b in ([ch["bundle_tiktok"]] if ch.get("bundle_tiktok") else TIKTOK):
        if m.co_app(b):
            m.mo_lai(b)      # mở lại từ đầu để đường đi luôn bắt đầu cùng một chỗ
            time.sleep(6)
            return
    raise Loi("Không thấy TikTok. Mở TikTok trên iPhone, chạy 'quet.py thu', "
              "rồi điền mã app nó in ra vào bundle_tiktok trong cau-hinh.json")


def noi(ch):
    return (MayAppium if ch.get("cach") == "appium" else MayMobilecli)(ch)


def lenh_thu(ch):
    m = noi(ch)
    try:
        im, app = m.chup(), m.app_dang_mo()
    finally:
        m.dong()
    w, h = im.size
    ve = ImageDraw.Draw(im)
    for i in range(1, 10):
        ve.line((w * i / 10, 0, w * i / 10, h), fill="red")
        ve.line((0, h * i / 10, w, h * i / 10), fill="red")
        ve.text((w * i / 10 + 3, 2), f".{i}", fill="red")
        ve.text((3, h * i / 10 + 2), f".{i}", fill="red")
    (GOC / "ket-qua").mkdir(exist_ok=True)
    f = GOC / "ket-qua/thu.png"
    im.save(f)
    print(f"Kết nối được. App đang mở: {app}\nẢnh có lưới: {f}")


def lenh_quet(ch):
    kiem_cau_hinh(ch)
    m = noi(ch)
    d, anh = None, []
    try:
        d = thu_muc_moi()
        for n in ch["nguon"]:
            if not n.get("tu_man_hinh_hien_tai"):
                mo_tiktok(m, ch)
            try:
                for b in n.get("duong_di", []):
                    if "cham_chu" in b:
                        m.bam_chu(b["cham_chu"])
                    elif "cham_toado" in b:
                        m.bam(*b["cham_toado"])
                    else:
                        time.sleep(min(float(b["cho"]), 30))
                    time.sleep(2)
            except Loi as e:
                f = d / f"loi_{n['ten']}.png"
                m.chup().save(f)
                print(f"Bỏ nguồn {n['ten']}: {e}. Ảnh lúc lỗi: {f}")
                continue
            truoc, dung = None, 0
            for i in range(int(n.get("so_man", 15))):
                if len(anh) >= TOI_DA:
                    print(f"Đã đủ {TOI_DA} màn, dừng.")
                    break
                if i % 5 == 0 and m.dang_xac_minh():
                    raise Loi("TikTok đang hỏi xác minh. Tự xử lý trên iPhone, hôm nay đừng quét tiếp.")
                im = m.chup()
                nay = nho(im)
                dung = dung + 1 if truoc and khac(truoc, nay) < 1 else 0
                if dung == 0:
                    f = d / "anh" / f"{n['ten']}_{i + 1:02d}.png"
                    im.save(f)
                    anh.append(f)
                elif dung >= 2:
                    print(f"{n['ten']}: hết danh sách.")
                    break
                truoc = nay
                m.cuon()
                time.sleep(2.5)
    except (Loi, KeyboardInterrupt) as e:
        if anh:
            ghep(anh, d)
            print(f"Dừng giữa chừng, đã lưu {len(anh)} màn ở {d}")
        raise e if isinstance(e, Loi) else Loi("Bạn đã dừng.")
    finally:
        m.dong()
    xong(d, anh)


def lenh_video(tep):
    if not shutil.which("ffmpeg"):
        raise Loi("Cần ffmpeg: brew install ffmpeg")
    if not Path(tep).is_file():
        raise Loi(f"Không thấy tệp {tep}")
    d = thu_muc_moi()
    tam = d / "tam"
    tam.mkdir()
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(Path(tep).resolve()), "-vf", "fps=3,scale=750:-2",
                        "-t", "600", str(tam / "%05d.png")], capture_output=True, text=True)
    if r.returncode:
        raise Loi("ffmpeg không đọc được video: " + r.stderr[-300:])
    khung = sorted(tam.glob("*.png"))
    anh, giu, truoc = [], None, None
    for f in khung:
        with Image.open(f) as im:
            nay = nho(im)
        dung_yen = truoc is not None and khac(truoc, nay) < 2      # tay đang dừng, chữ rõ
        if dung_yen and (giu is None or khac(giu, nay) > 4):
            moi = d / "anh" / f"video_{len(anh) + 1:02d}.png"
            shutil.copy(f, moi)
            anh.append(moi)
            giu = nay
        truoc = nay
    shutil.rmtree(tam)
    if len(anh) > 60:
        print(f"Có {len(anh)} màn, chỉ giữ 60 màn đầu.")
        for f in anh[60:]:
            f.unlink()
        anh = anh[:60]
    if not anh:
        raise Loi("Không có lúc nào màn hình đứng yên. Quay lại, mỗi lần vuốt dừng khoảng 1 giây.")
    xong(d, anh)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="lenh", required=True)
    s.add_parser("thu")
    s.add_parser("quet")
    s.add_parser("video").add_argument("tep")
    a = p.parse_args()
    may_chu = None
    try:
        if a.lenh == "video":
            return lenh_video(a.tep)
        ch = json.loads((GOC / "cau-hinh.json").read_text(encoding="utf-8"))
        if a.lenh == "quet":
            kiem_cau_hinh(ch)
        if ch.get("cach", "mobilecli") not in ("mobilecli", "appium"):
            raise Loi("cach trong cau-hinh.json phải là mobilecli hoặc appium")
        if not ch.get("udid"):
            raise Loi("Điền udid vào cau-hinh.json (lấy bằng ./scripts/kiem-tra-may.sh)")
        if ch.get("cach") == "appium":
            may_chu = mo_appium()
        (lenh_thu if a.lenh == "thu" else lenh_quet)(ch)
    except (Loi, json.JSONDecodeError) as e:
        sys.exit(f"LỖI: {e}")
    finally:
        if may_chu:
            may_chu.terminate()


if __name__ == "__main__":
    main()
