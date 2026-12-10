#! /usr/bin/python
#coding=utf-8

def scope():
    global var1
    var1 = 1
    var2 = 2
    print(f"var1&2 in scope = {var1},{var2}")
var1 = 10
var2 = 20
print(f"var1&2 in main = {var1},{var2}")
scope()
print(f"var1&2 in main = {var1},{var2}")