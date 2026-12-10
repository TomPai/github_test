#! /usr/bin/python 
#coding=utf-8 

height = float(input("請輸入身高(cm)："))
weight = float(input("請輸入體重(kg)："))
bmi = weight / ((height/100) ** 2)
print(f"BMI 值為 {bmi:.2f}")

if( bmi >= 35.0):
    print(f"BMI 值為 {bmi:.2f}，屬於重度肥胖")
elif(bmi>= 30.0):
    print(f"BMI 值為 {bmi:.2f}，屬於中度肥胖")
elif(bmi>= 27.0):
    print(f"BMI 值為 {bmi:.2f}，屬於輕度肥胖")
elif(bmi>= 24.0):
    print(f"BMI 值為 {bmi:.2f}，屬於稍重")
elif(bmi>= 18.6):
    print(f"BMI 值為 {bmi:.2f}，屬於正常")    
else:
    print(f"BMI 值為 {bmi:.2f}，屬於體重過輕")
