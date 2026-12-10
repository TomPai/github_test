#! /usr/bin/python
#coding=utf-8

def scope():
    var1 =1
    print(f"var1 in scope = {var1}")
var1 = 10
var2 = 20
scope()
print(f"var1 in main = {var1}")

