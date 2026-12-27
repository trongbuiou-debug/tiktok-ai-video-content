import sys; GOI="/mnt/project-files/github-repo"; import os; DAY=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[DAY+"/../ma-nguon-khop"]
import numpy as np, skia, khop
exec(open(GOI+"/scripts/ve_co_ban.py").read()); exec("def dan("+open(GOI+"/scripts/bear_d.py").read().split("def dan(")[1]); exec(open(GOI+"/scripts/nen_viet.py").read()); exec(open(DAY+"/nen_sai_gon.py").read())
def canh(k, ds, t=2.0, mua_=0, y=1560, co=1.02):
    a = nen_sg(k).copy() if k in ("benthanh","bensong","comtam") else Image.new("RGBA",(W,H))
    if k not in ("benthanh","bensong","comtam"): nen(a,k,t,0)
    a = a.convert("RGBA").resize((1080,1920), Image.LANCZOS); s = skia.Surface(1080,1920); c = s.getCanvas()
    for w,x,p in ds: khop.ve(c, w, khop.tu_the(**p), x, y, co)
    n = Image.fromarray(s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)); a.alpha_composite(n)
    if mua_: mua(a,t)
    return a.convert("RGB")
X=dict(vaiR=60,khuyuR=165,tayR="xoe")
D=[("benthanh",[("T",770,dict(mat="goc",vaiR=46,khuyuR=-40)),("G",310,dict(mat="cuoi",vaiL=95,khuyuL=165,tayL="xoe",dau=-5))],0),
("comtam",[("T",790,dict(mat="yeu",vaiL=38,khuyuL=-62,vaiR=38,khuyuR=-62)),("G",330,dict(mat="vui",noi=.6,vaiR=70,khuyuR=120,tayR="chi"))],0),
("bensong",[("T",770,dict(mat="nghi",dau=3)),("G",310,dict(mat="vui",vaiR=50,khuyuR=150,tayR="V"))],0),
("hem",[("T",780,dict(mat="soc",vaiL=70,khuyuL=150,vaiR=70,khuyuR=150,tayL="xoe",tayR="xoe")),("G",310,dict(mat="buon",vaiL=45,khuyuL=-60,vaiR=45,khuyuR=-60))],1),
("caphe",[("T",780,dict(mat="goc",vaiL=40,khuyuL=155,tayL="chi")),("G",310,dict(mat="gian",noi=.7,vaiL=46,khuyuL=-55,vaiR=46,khuyuR=-55))],0),
("phong",[("T",780,dict(mat="met",dau=5)),("G",310,dict(mat="cuoi",vaiL=95,khuyuL=165,vaiR=95,khuyuR=165,tayL="xoe",tayR="xoe"))],0)]
if __name__=="__main__":
    im=[]
    for k,ds,m in D: i=canh(k,ds,2.0,m); i.save(f"{k}.png"); im.append(i.resize((660,1173),3))
    o=Image.new("RGB",(660*3,1173*2))
    for i,x in enumerate(im): o.paste(x,(i%3*660,i//3*1173))
    o.save("bang.png")
