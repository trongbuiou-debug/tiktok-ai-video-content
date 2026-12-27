from PIL import Image,ImageDraw,ImageFilter,ImageChops
def cat(src,P,out,bl=1.2,dx=0):
    a=Image.open(src).convert("RGBA"); m=Image.new("L",(a.width*4,a.height*4),0); ImageDraw.Draw(m).polygon([((x-dx)*4,y*4) for x,y in P],fill=255); m=m.resize(a.size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(bl)); a.putalpha(ImageChops.multiply(m,a.getchannel("A"))); a=a.crop(a.getbbox()); a.save(out); return a
B="51c/anh/51b.png"
R=[cat(B,p,f"51c/anh/51{n}.png",.6,270) for n,p in dict(o=[(268,30),(322,36),(362,192),(346,200),(500,808),(468,820),(308,200)],g=[(374,0),(432,4),(460,168),(442,175),(531,782),(499,792),(396,170)],y=[(482,0),(538,0),(546,170),(529,176),(563,780),(532,790),(494,160)],d=[(594,8),(640,8),(641,186),(622,192),(599,797),(564,795),(588,180)],p=[(692,12),(742,16),(727,194),(712,196),(632,812),(596,806),(674,180)]).items()]
b=cat("52c/anh/52c.png",[(54,24),(120,20),(195,22),(196,97),(204,99),(203,130),(190,132),(189,192),(222,204),(232,234),(246,270),(243,330),(221,420),(215,500),(226,570),(246,630),(252,700),(247,770),(236,840),(226,901),(28,901),(16,840),(4,770),(0,700),(4,640),(20,560),(29,500),(26,420),(12,340),(8,270),(22,234),(34,206),(66,192),(66,132),(50,130),(50,99),(54,97)],"52c/anh/52d.png",.8)
w=Image.new("RGB",(1000,920),(60,120,220)); x=5
for i in R+[b]: w.paste(i,(x,5),i); x+=i.width-30
w.save("/tmp/r.jpg")
for n,g,bx in (("o",14.2,0),("g",9.2,0),("y",3.6,0),("d",-1.6,0),("p",-7.4,0)):                    # dựng đứng từng cây, cùng cỡ
    a=Image.open(f"51c/anh/51{n}.png").rotate(-g,Image.BICUBIC,expand=True); b=a.getchannel("A").point(lambda v:255 if v>60 else 0).getbbox(); a=a.crop(b); k=800/a.height; a=a.resize((round(a.width*k),800),Image.LANCZOS); o=Image.new("RGBA",(120,800),(0,0,0,0)); o.paste(a,((120-a.width)//2,0)); o.save(f"51c/anh/51{n}.png"); print(n,a.size)
w=Image.new("RGB",(620,800),(60,120,220))
for i,n in enumerate("ogydp"): z=Image.open(f"51c/anh/51{n}.png"); w.paste(z,(i*124,0),z)
w.save("/tmp/s.jpg")
