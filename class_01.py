#! /usr/bin/python
#coding=utf-8

class MyClass: 
    textB="CDE"
    def __init__(self):        
        self.textA = "ABC"
    def clear(self):
        self.textA=""
        self.textB=""

A = MyClass()
print("1 text="+A.textA+", text1="+A.textB)
A.clear()
print("2 text="+A.textA+", text1="+A.textB)
