#! /usr/bin/python
#coding=utf-8

num = int(input("enter a number:"))
sum=0
i=1
print ("the total sum:", end="") 
while (i<=num): 
   if(i==num):
       print (f"{i}", end="") 
   else:
       print (f"{i}", end="+") 
   sum = sum + i
   i=i+1
print(f"={sum}, i={i}")    

num = int(input("enter a number:"))
sum=0
i=1
print ("the total sum:", end="") 
while (i<=num): 
   if(i==num):
       print (f"{i}", end="") 
   else:
       print (f"{i}", end="+") 
   sum = sum + i
   i=i+1
print(f"={sum}, i={i}")    