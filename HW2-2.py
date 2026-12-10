#! /usr/bin/python
#coding=utf-8

def tempatureConvert(t:float):

    return t*1.8+32.0

c_temp = int(input("請輸入攝氏溫度:"))
f_temp=tempatureConvert(c_temp)
print(f"華氏溫度:{f_temp:.1f}度")
