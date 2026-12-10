#! /usr/bin/python
#coding=utf-8

try:
    with open("data1.txt") as file3:
         data3 = file3.read() 
         print(data3)
except:
    print("Error")

try:
    pwd = int(input("Enter password:"))
    print(f"Password: {pwd}")
except :
    print("Error Password")

try:
    num1 = int(input("Enter num1:"))
    num2 = int(input("Enter num2:"))    
    r = num1/num2
except KeyboardInterrupt:
    print("KeyboardInterrupt!")    
except ValueError:
    print(f"ValueError:{ValueError}") 
except Exception as e:
    print(f"Error:{e}")    
else:
    print(f"ans={r}")  
finally:
    print("always do this line!")   