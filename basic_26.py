#! /usr/bin/python
#coding=utf-8

def buy(*price): 
    print(price)

buy(1,2,3,4) # *price is tuble format
 
data=("bill",1,"tt") #data is tuble format
buy(*data) 
buy(data) 
list_data = ["bill",1,"tt"]
buy(*list_data) 
buy(list_data) 