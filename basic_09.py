#! /usr/bin/python 
#coding=utf-8 

var1=10
if(var1==10): print("Value of expression is 100")

var2=70
if(var2==80): 
    print("Value of expression is 80")
print("Value of expression is 70") 

pw=input("請輸入密碼: ")
if(pw=='1234'): 
    print(f"Value of pw is {pw}")
else:
    print(f"Value of pw is error")
score=input("請輸入score: ")
if(int(score)>=90): 
    print(f"Value of score is A+")
elif(int(score)>=80): 
    print(f"Value of score is A")
elif(int(score)>=70): 
    print(f"Value of score is B")
elif(int(score)>=60): 
    print(f"Value of score is C")
else:            
    print(f"Value of score is D")
