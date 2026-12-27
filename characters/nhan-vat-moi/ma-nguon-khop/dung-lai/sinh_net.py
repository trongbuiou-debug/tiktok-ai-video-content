# tạo khop/net_ve.py từ nhan_vat.py: chỉ giữ phần nét vẽ, đổi miệng thành tham số liên tục
s=open('nhan_vat.py').read()
def doan(a,b): i=s.index(a); return s[i:s.index(b,i)]
o='"""Nét vẽ vector: mắt, chân mày, miệng, bàn tay, cổ tay áo. Mỗi hàm trả chuỗi svg."""\nimport math\n'
o+=doan('AO = {','LE = ')+doan('def net(','# ---------------- mắt bé gái')+doan('def _mat_G','# ---------------- miệng')+doan('def _mat_T','@lru_cache(maxsize=400)')+doan('def ban_tay','# tư thế có sẵn')
m=doan('def _mieng','# ---------------- mắt cậu trai')
m=m.replace('w, h = ((13, 9), (19, 17), (23, 27))[noi - 1]','w, h = 11 + 13 * noi, 5 + 24 * noi').replace('noi > 1 and','noi > .3 and').replace('if noi and kieu','if noi > .05 and kieu').replace('and not noi:','and noi <= .05:')
o+=m
o+='''
TAM_MAT = {"G": ((224, 466), (330, 474)), "T": ((576, 440), (684, 427))}
TAM_MIENG = {"G": (271, 530), "T": (641, 484)}
def mat(who, ben, kieu, nx, ny): return (_mat_G if who == "G" else _mat_T)(ben, kieu, nx, ny)
def may(who, kieu): return "".join(_may(d) if who == "G" else _day(d) for d in (MAY_G if who == "G" else MAY_T)[kieu])
def mieng(who, kieu, noi): return _mieng(who, kieu, noi)
def co_tay_ao(who, w):
    ao, bong, ink = AO[who]
    return to(f"M{-w} 6 Q{-w-2} -4 {-w+3} -15 Q0 -9 {w-3} -15 Q{w+2} -4 {w} 6 Q0 15 {-w} 6Z", ao, 3.4, ink) + to(f"M{-w+1.5} 6 Q{-w} -3 {-w+4.5} -12 L{-w+12} -10 Q{-w+8} 0 {-w+11} 9Z", bong)
'''
open('khop/net_ve.py','w').write(o)
