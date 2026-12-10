#! /usr/bin/python
#coding=utf-8

def cal(b:int,e:int):
    sum_v=0
    mul_v=1
    for i in range(b,e+1):
        sum_v += i
        mul_v *= i
    return sum_v, mul_v

snum = int(input("Enter start number(>0):"))
enum = int(input("Enter end number:"))
result1, result2 = cal(snum,enum)
print(f"Start number:{snum}, end number:{enum}, sum={result1}, multipl value={result2}")

