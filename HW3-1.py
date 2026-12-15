class Trapezoid:
    def __init__(self,t,b,h):
        self.t=t
        self.b=b
        self.h=h
    def area(self):       
        return ((self.t+self.b)*self.h)/2.0

top = int(input("請輸入上底的數字:"))
print(F"您輸入上底數字:{top}")
bottom = int(input("請輸入下底的數字:"))
print(F"您輸入下底的數字:{bottom}")
height = int(input("請輸入高的數字:"))
print(F"您輸入高的數字:{height}")

t = Trapezoid(top,bottom,height)
print(F"Trapezoid area = {t.area()}")
      
