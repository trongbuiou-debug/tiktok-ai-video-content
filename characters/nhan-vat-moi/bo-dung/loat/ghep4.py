"""ghep4.py NN: moi/NN.py (NGHI, TEM, CODE trần) -> NNc/canh.py"""
import sys
for n in sys.argv[1:]:
    s=open(f"moi/{n}.py",encoding="utf-8").read(); a,b=s.split("#---\n",1)
    open(f"{n}c/canh.py","w",encoding="utf-8").write(a+'exec(open(os.environ.get("DAU_PHIM", "/home/user/lo/them.py"), encoding="utf-8").read())\n'+open("chung4.py",encoding="utf-8").read()+b)
