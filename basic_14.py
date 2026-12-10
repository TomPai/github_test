#! /usr/bin/python 
#coding=utf-8 

print("-------1---------")
for le in 'python': 
    print(f"1:current letter: {le}")  
    print('2:current letter:', le)
print("-------2---------")
fruits=['banana', 'apple', 'mango']
for fru in fruits:
    print(f"current fruit: {fru}")
print("-------3---------")
fruits={'banana':20, 'apple':15, 'mango':25}
for fru in fruits:
    print(f"current fruit: {fru}, price: {fruits[fru]}")
for fru_name, fru_price in fruits.items():
    print(f"current fruit: {fru_name}, price: {fru_price}")

print("-------4-字串--------")    
list_data=[]
for nam, num in fruits.items():
    list_data.append(f"{nam}:{num}")
    print(list_data)
print("-------5-字典--------")    
list_data=[]
for nam, num in fruits.items():
    list_data.append(nam)
    list_data.append(num)
    print(list_data)
print("-------6--多個字典-------")  
items=[
    {'name':'apple', 'price':15, 'qty':5},
    {'name':'banana', 'price':20, 'qty':10}
]
print(items )
print(items[0] )
print("1-name:"+items[0].get('name') + ", price:" + str(items[0].get('price')) + ", qty:" + str(items[0].get('qty')) )
print("1-name:"+items[0]['name'] + ", price:" + str(items[0]['price']) + ", qty:" + str(items[0]['qty']) )
for item in items:
    print(f"2-name:{item.get('name')}, price:{item.get('price')}, qty:{item.get('qty')}")
for item in items:
    print(f"3-name:{item['name']}, price:{item['price']}, qty:{item['qty']}")

print("-------7-call value------")     
list_data1  =[1,2,3,4,5]
for e in list_data1:# e is local variable
    e=e+10
print(list_data1)   
words = ["Python", "字串", "相加"]
print(" ".join(words))  # 輸出：Python 字串 相加
print("-------7-call referance------")  
print(items)    
for item in items:
    item['price']=item['price']+10
print(items)    
