#! /usr/bin/python
#coding=utf-8

file = open("data.txt") 
data = file.read() 
print(data)
file.close() 

with open("data.txt") as file2:
    data2= file2.read() 
    print(data)

    