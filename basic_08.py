#! /usr/bin/python 
#coding=utf-8 

chinese = input("請輸入ch: ")
mathch = input("請輸入mathch: ")
engch = input("請輸入engch: ")
print(f"{chinese},{mathch},{engch}")
print(type(chinese))
print(type(mathch))
print(type(engch))
sum=chinese+mathch+engch
print(f"sum={sum}")
sum=int(chinese)+int(mathch)+int(engch)
print(f"sum={sum}")
avg = sum / 3.0
print(f"avg={avg}")
print(f"sum={sum} avg={avg:.2f}")