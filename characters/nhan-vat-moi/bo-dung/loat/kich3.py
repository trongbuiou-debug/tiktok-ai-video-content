"""Bản 'c': món hàng ra trong 10 giây đầu. Mỗi dòng cảnh: (nguồn, [câu]) ; nguồn là số cảnh cũ hoặc tên hàm mới; câu None thì giữ lời cũ."""
import json, os, shutil, glob
P={}
P['35']=[('M0',"B phấn khích: Nhìn nè! Tui kéo nguyên bầu trời sao xuống sân nhà!"),
 ('M1',"M sốc: Trời, bà ăn cắp sao hả?\nB vui: Mua chớ! Đèn LED rủ rèm nè! ## Mua chớ! Đèn lét rủ rèm nè!"),
 (3,"B buồn: Hồi chưa có nó, sân tối thui. Bạn tới chơi, ngồi năm phút là đòi về."),(4,None),(5,None),
 ('M5',"B vui: Dây đèn này cũng vậy: đốm nhỏ li ti, rủ xuống là thành màn sao."),(7,None),(8,None),
 (9,"B vui: Đèn ở giỏ hàng góc trái nha. Ai bị mất sao thì qua nhà tui nhận!")]
P['36']=[('M0',"M tỉnh rụi: Còn một phần trăm. Kền kền tới rồi kìa."),(3,"M sốc: Khoan! Đất rung! Con gì bự vậy?"),(4,None),
 (2,"M thường: Hồi chưa có nó, cả bầy bám cái ổ sau tủ lạnh, hông dám rời đi.\nB giận: Ông ngồi chồm hổm ở đó hai tiếng rồi á!"),
 ('M4',"M vui: Giờ cáp gắn sẵn trên mình nó, khỏi đi mượn dây của ai hết!"),(6,None),(5,None),(7,None),(8,None),(9,None)]
P['37']=[('M0',"B sốc: Lật điện thoại lên coi! Ốp của bạn có vàng khè vầy hông?"),
 ('M1',"B giận: Quăng cái áo mưa cháo lòng đó đi! Thay ốp vân da nè!"),(5,None),(6,None),
 (1,"M vui: Khoan! Ốp cũ dơ chút thôi mà. Để tui chà!\nB tỉnh rụi: Chà chi cho mỏi tay."),(2,None),(7,None),(8,None),(9,None)]
P['38']=[('M0',"B phấn khích: Một cái mặt, hai số phận!\nM sốc: Á! Sao bên này là gấu trúc?"),
 (5,"B phấn khích: Tại ông thiếu cái đèn này: đèn kẹp điện thoại nè!"),(1,"B thường: Đèn trần rọi từ trên xuống, hốc mắt tối thui, nên ông thành gấu trúc."),
 (6,"B vui: Đèn này rọi từ phía trước, lấp hết bóng đen dưới mắt!"),(3,"B thường: Trong máy, mỗi ô này hứng ánh sáng để tô màu. Thiếu sáng, tụi nó tô đại!"),
 ('M5',"B vui: Mấy ô ăn no rồi, tô đúng màu liền!"),(4,None),(7,None),(8,None),(9,None)]
P['39']=[('M0',"M sốc: Cứu, cứu tui! Cái túi nó nuốt tui!\nB tỉnh rụi: Ai biểu ông thò tay vô tìm chìa khóa."),
 (5,"B phấn khích: Đổi liền! Túi Midori nè, vải taslan chần bông! ## Đổi liền! Túi Mi đô ri nè, vải tát lan chần bông!"),(6,None),
 (1,"B tỉnh rụi: Còn cái túi cũ hả? Lặn vô coi là biết."),(2,None),(3,None),(7,None),(8,None),(9,None)]
P['40']=[('M0',"B sốc: Coi chừng! Nguyên đàn trâu đang chạy vô lỗ tai bạn kìa!"),
 ('M1',"B phấn khích: Đóng cổng lại! Tai nghe chụp tai nè!"),(6,None),
 (0,"B tỉnh rụi: Mà trong tai bạn có một đám cỏ. Gãy rồi là hông mọc lại."),(1,None),(4,None),(7,None),(8,None),(9,None)]
P['41']=[('M0',"B giận: Bắt quả tang! Cục mút uống trộm hết kem nền của tui!"),
 ('M1',"B phấn khích: Cho nó nghỉ việc! Đổi qua mút Mastige nè! ## Cho nó nghỉ việc! Đổi qua mút Mát ti nè!"),
 (3,"B thường: Mà mút nào trong bụng cũng toàn lỗ. Khô khốc là nó khát, gặp kem là hút cái rột!"),(4,None),
 (5,"B vui: Nên trước khi xài, mời nó uống nước no bụng cái đã!"),(6,None),(7,None),(8,None),(9,None)]
P['42']=[('M0',"B sốc: Dừng tay! Rửa mặt nghe kít kít là da đang kêu cứu đó!"),
 (5,"B phấn khích: Đổi liền! Sữa rửa mặt CeraVe, cho da thường tới da dầu. ## Đổi liền! Sữa rửa mặt Xê ra vi, cho da thường tới da dầu."),
 (1,None),(7,None),(3,"B sốc: Còn chà mạnh tay, là cạy luôn hồ của tường rồi!"),(4,None),(6,None),(8,None),(9,None),(10,None)]
def cau(s):
    L=[]
    for d in s.split("\n"):
        a,b=d.split(": ",1); w,cx=a.split(" ",1); t=b.split(" ## "); m={"cx":cx}
        if len(t)>1: m["doc"]=t[1]
        L.append([w,t[0],m])
    return L
if __name__=="__main__":
    for n,S in P.items():
        cu=json.load(open(n+"/script.json")); D=n+"c"; os.makedirs(D+"/vo",exist_ok=True)
        if not os.path.exists(D+"/anh"): shutil.copytree(n+"/anh",D+"/anh")
        kho={open(f).read():f[:-4] for f in glob.glob(n+"/vo/*.wav.txt")}; O=[]; moi=0
        for i,(k,s) in enumerate(S):
            L=cu[k] if s is None else cau(s); O.append(L)
            for j,x in enumerate(L):
                key=x[2]["cx"]+"|"+x[2].get("doc",x[1]); o=f"{D}/vo/{i}_{j}.wav"
                if os.path.exists(o+".txt") and open(o+".txt").read()==key: continue
                if key in kho: shutil.copy(kho[key],o); open(o+".txt","w").write(key)
                else: moi+=1
        json.dump(O,open(D+"/script.json","w"),ensure_ascii=False); print(D,len(O),"cảnh, câu thu mới:",moi, "chữ:",sum(len(x[1].split()) for c in O for x in c))
