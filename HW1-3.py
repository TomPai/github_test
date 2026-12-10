#! /usr/bin/python 
#coding=utf-8 

method=str(input("要轉換(1)公尺->英尺(2)公斤->英磅:"))
if method=="1":
    meter=float(input("請輸入公尺數:"))
    feet=meter*3.2808
    print(f"{meter} 公尺 = {feet:f} 英尺")
elif method=="2":
    kilogram=float(input("請輸入公斤數:"))
    pound=kilogram*2.2046
    print(f"{kilogram} 公斤 = {pound:f} 英磅")
else:
    print("無此的選項")
