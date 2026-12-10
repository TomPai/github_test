#! /usr/bin/python
#coding=utf-8

class SmallMath:
    def __init__(self,x,y):	
        self.x = x
        self.y = y
    def add(self):
        return self.x+self.y	
    def mul(self):
        return self.x*self.y			
    def sub(self):	
        return self.x-self.y				
    def div(self):	
        if self.y != 0:			
            return self.x/self.y
        else:
            return "divisor value is zero!"	

s = SmallMath(10,30)
print(f"add={s.add()}")
print(f"mul={s.mul()}")
print(f"sub={s.sub()}")
print(f"div={s.div()}")							