from rembg import remove,new_session
from PIL import Image,ImageDraw,ImageFilter
import numpy as np, cv2
S=new_session("isnet-general-use"); k=4
def cr(P,n=10):
    P=[np.array(p,float) for p in P]; o=[]; m=len(P)
    for i in range(m):
        a,b,c,d=P[i-1],P[i],P[(i+1)%m],P[(i+2)%m]
        for j in range(n): t=j/n; o.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o
def anh(n): a=Image.open(f"{n}.png").convert("RGB"); return a.resize((3200,3200),Image.LANCZOS).filter(ImageFilter.UnsharpMask(5,80,2))
def mk(*ps,smooth=True):
    m=Image.new("L",(3200,3200),0); d=ImageDraw.Draw(m)
    for p in ps: d.polygon([(x*k,y*k) for x,y in (cr(p) if smooth else p)],fill=255)
    return m
def luu(a,m,t):
    m=m.filter(ImageFilter.GaussianBlur(1.6)); o=a.convert("RGBA"); o.putalpha(m); o=o.crop(m.getbbox()); o.save(f"d{t}.png"); print(t,o.size)
def rb(n,b,ng=110,lap=True,giu=1):
    a=Image.open(f"{n}.png").convert("RGB").crop(b); a=a.resize((a.width*3,a.height*3),Image.LANCZOS); al=np.array(remove(a,session=S))[...,3]; q=(al>ng).astype(np.uint8)
    q=cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)) if lap else q
    N,L,st,_=cv2.connectedComponentsWithStats(q); q=(L==1+np.argmax(st[1:,4])).astype(np.uint8)
    if lap: C,_=cv2.findContours(q,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); q=cv2.drawContours(np.zeros_like(q),C,-1,1,-1)
    M=Image.new("L",(3200,3200),0); M.paste(Image.fromarray(q*255).resize(((b[2]-b[0])*4,(b[3]-b[1])*4),Image.LANCZOS),(b[0]*4,b[1]*4)); return M
a=anh(34); m=mk([(165,200),(573,196),(569,655),(170,657)],[(492,505),(506,502),(515,512),(532,500),(545,512),(562,535),(600,560),(622,571),(604,585),(594,602),(592,622),(597,640),(602,650),(560,660),(520,672),(487,680),(478,668),(462,630),(460,590),(468,550),(480,515)],smooth=False); d=ImageDraw.Draw(m)
for P in ([(625,573),(631,583),(650,604),(647,623),(631,645),(607,650)],[(622,574),(630,590),(634,607),(626,626),(607,643)]): d.line([(x*4,y*4) for x,y in P],fill=255,width=26,joint="curve")
luu(a,m,"34")
m2=mk([(532,500),(545,512),(562,535),(600,560),(622,571),(604,585),(594,602),(592,622),(597,640),(602,650),(560,660),(520,672),(487,680),(478,668),(470,640),(478,590),(490,560),(505,530)],smooth=False); d=ImageDraw.Draw(m2)
for P in ([(625,573),(631,583),(650,604),(647,623),(631,645),(607,650)],[(622,574),(630,590),(634,607),(626,626),(607,643)]): d.line([(x*4,y*4) for x,y in P],fill=255,width=26,joint="curve")
luu(a,m2,"34b")
a=anh(40); m=rb(40,(130,190,720,790),90); h=mk([(299,436),(319,396),(358,346),(440,308),(446,296),(505,299),(564,325),(590,366),(602,425),(599,455),(564,525),(555,537),(528,510),(481,496),(434,505),(399,537),(377,545),(369,502),(352,466),(328,443)]); m.paste(0,(0,0),h); m.paste(0,(0,0),mk([(480,180),(720,180),(720,300),(655,300),(628,262),(592,243),(560,234),(520,229),(480,229)],smooth=False)); luu(a,m,"40")
a=anh(41); luu(a,mk([(160,288),(167,286),(205,310),(240,334),(245,345),(243,370),(235,395),(220,420),(205,436),(197,439),(188,434),(170,415),(155,392),(145,365),(142,345),(146,318),(153,298)]),"41"); luu(a,mk([(112,176),(275,176),(275,474),(112,474)],smooth=False),"41b")
a=anh(42); p=a.load(); r=np.array(a); r[250*4:345*4,486*4:578*4]=np.clip(236+(np.arange(486*4,578*4)/4-494)*1.1,232,250)[None,:,None]; r0=np.array(a); 
yy,xx=np.mgrid[0:3200,0:3200]; c=(xx/4-531.5)**2+(yy/4-297.5)**2<48**2; txt=(r0.astype(int)[...,0]-r0.astype(int)[...,1]<25)&(yy/4>332); r0[c&~txt]=r[c&~txt]; a=Image.fromarray(r0)
B=[(587,262),(575,272),(530,280),(505,295),(494,320),(493,680),(497,710),(510,730),(530,738),(725,738),(750,730),(762,705),(764,680),(764,330),(757,300),(735,283),(690,275),(677,262),(676,205),(668,198),(653,196),(650,152),(690,153),(716,160),(724,157),(712,146),(650,137),(598,137),(599,146),(608,150),(608,196),(592,198),(584,206)]; luu(a,mk(B,smooth=False),"42")
a=anh(38); q=Image.new("L",(3200,3200),0); ImageDraw.Draw(q).rounded_rectangle((207*4,23*4,607*4,272*4),140,fill=255); m=rb(38,(180,255,620,800),110); m.paste(255,(0,0),q); luu(a,m,"38")
a=anh(36); luu(a,mk([(512,225),(530,212),(560,210),(690,204),(715,214),(730,235),(732,300),(732,560),(728,610),(715,630),(680,643),(640,642),(580,637),(520,632),(512,615),(509,580),(508,400),(508,260)]),"36b"); luu(a,rb(36,(260,200,492,650)),"36a")
a=anh(37)
for t,b in (("37a",(150,70,445,405)),("37b",(228,170,560,550)),("37c",(440,180,760,560)),("37d",(120,470,370,800)),("37e",(345,500,620,800))): luu(a,rb(37,b),t)
a=anh(39); luu(a,rb(39,(40,230,490,640),lap=False),"39"); a=anh(33); luu(a,rb(33,(430,20,800,790),lap=False),"33"); luu(a,rb(33,(360,360,450,690)),"33b")
T=["40","34b","42","37a","34"][:5];T0=["34","34b","40","41","41b","42","38","36a","36b","37a","37b","37c","37d","37e","39","33"]
W=Image.new("RGB",(2000,1000),(40,170,150))
for i,t in enumerate(T): x=Image.open(f"d{t}.png"); x.thumbnail((245,490)); W.paste(x,(i%8*250,i//8*500),x)
W.save("cat2.jpg",quality=90)
