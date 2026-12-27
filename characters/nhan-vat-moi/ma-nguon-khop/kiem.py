"""Kiểm độ mượt: đo quãng nhảy của từng khớp giữa hai khung liên tiếp và độ trượt chân khi đi."""
from demo import *
for w in "GT":
    ten=["cổ","đầu"]+[a+b for b in "LR" for a in("vai","khuỷu","cổ tay","gối","cổ chân")]; Q=[]; s=skia.Surface(8,8).getCanvas()
    for i in range(int(DAI*FPS)):
        p=PH[w](i/FPS); J=xuong(w,p); X=XUONG[w]; L=[J["N"](X["co"]),J["D"](MAT_TAM[w])]
        for b in (0,1):
            k="LR"[b]; h,g,c=[np.array(q,float) for q in X["chan"][b]]; A=J["M"](h); C=np.array(X["dung"][b],float)+(p["c"+k+"x"],p["c"+k+"y"]); l1,l2=np.hypot(*(g-h)),np.hypot(*(c-g))
            import khop; G,_=ik(A,C,l1,l2,b,khop._goi(w,l1+l2-np.hypot(*(C-A)),p["g"+k])); t=J["tay"][b]; L+=[t.P[0],t.E,t.W,G,C]
        Q.append(np.array(L)+(troi(i/FPS)/CO+p["dx"],p["dy"]))
    Q=np.array(Q); v=np.hypot(*np.moveaxis(np.diff(Q,axis=0),-1,0)); a=np.hypot(*np.moveaxis(np.diff(Q,2,axis=0),-1,0)); pass
    print(w,"bước lớn nhất mỗi khung:",{n:(round(float(v[:,j].max()),1),round(int(v[:,j].argmax())/60,2)) for j,n in enumerate(ten)}); print("  đổi tốc độ lớn nhất:",{n:(round(float(a[:,j].max()),1),round(int(a[:,j].argmax())/60,2)) for j,n in enumerate(ten)})
    i0,i1=int(7*FPS),int(9.1*FPS); tr=[]
    for j,k in ((6,"L"),(11,"R")):
        for i in range(i0,i1):
            if PH[w].F[i]["c"+k+"y"]>-.01 and PH[w].F[i+1]["c"+k+"y"]>-.01: tr.append(abs(Q[i+1,j,0]-Q[i,j,0]))
    print("  trượt chân khi đi, điểm ảnh mỗi khung: lớn nhất",round(max(tr),3),"trung bình",round(sum(tr)/len(tr),3))
