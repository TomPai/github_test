#! /usr/bin/python
#coding=utf-8

def test1():
    print("...........xxxxxxxxxxxxx.")

test1()
test1()

def f1(x: int):
    return (x**2+x+1)
def f2(x: int,y:int):
    return (x**2+y**2+1)
def f3(x:int):
    if (x!=1):
        return x*f3(x-1)
    else:
        return 1
def f4(b:int,e:int):
    total=0
    for i in range(b,e+1):
        total += i
    return total

def f5(x:int,e:int):
    if (x!=e):
        return x+f5(x-1,e)
    else:
        return e

def opt(x,y):
    mul = x*y
    add = x+y
    minus = x-y
    div = x/y     
    return [mul,add,minus,div]   
def opt2(x,y):
    mul = x*y
    add = x+y
    minus = x-y
    div = x/y     
    return mul,add,minus,div   

 

print(f"f1(10) = {f1(10)}")
x=10
num1= f1(x)
print(f"f1({x}) = {num1}")

x=10
y=20
num2= f2(10,20)
print(f"f2({x},{y}) Value = {num2}")
print(f"f3(10)= 10! = {f3(10)}")   
print(f"f4(1,10)= {f4(1,10)}")    
print(f"f5(10,1)= {f5(10,1)}")  
list_num= opt(2,3)
print(f"{list_num[0]}, {list_num[1]}, {list_num[2]}, {list_num[3]:0.2f}")  
for va in list_num:
    print(va, end=", ")
print()  
num1,num2,num3,num4 =  opt(2,3)
print(f"{num1}, {num2}, {num3}, {num4:.2f}")

    