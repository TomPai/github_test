#! /usr/bin/python
#coding=utf-8

print("-------1---------")
for num in range(1,11):
    if(num==3):
        break # for
    print(num, end=" ")
print()
print('end 1')  

print("-------2---------")
for num in range(1,11):
    if(num==3):
        continue #for
    print(num, end=" ")
print()
print('end 2')  
