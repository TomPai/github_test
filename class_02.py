#! /usr/bin/python
#coding=utf-8

class Student:
    def __init__(self):
        self.sno=""
        self.name=""
    def iam(self):
        print(f"I am {self.no}:{self.name} 3Q")

s1 = Student()
s1.no = "1001"
s1.name = "John"
s1.iam()

s2 = Student()
s2.no = "1002"
s2.name = "Mary"
s2.iam()