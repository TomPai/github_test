#! /usr/bin/python
#coding=utf-8

def test():
    print("...........xxxxxxxxxxxxx.")
    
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