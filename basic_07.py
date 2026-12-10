#! /usr/bin/python 
#coding=utf-8 

dict = {"name": "john", "code":6734, "dept": "sales"}
print(dict.get("name"))
print(dict.get("code"))
print(dict.get("dept"))

dict['one'] = "This is one" 
dict[2] = "This is two" 
print(dict)

tinydict = {'name': 'john','code':6734, 'dept': 'sales'} 

#修改字典 
tinydict['name']="mary" 
print(tinydict['name']) # 輸出所有值 
 
#删除字典元素 
del tinydict['name'] # 删除键是'Name'的条目
print(tinydict) # 輸出所有值 

# print(dict['sample']) # error 輸出所有鍵
print(dict.get('sample')) # 輸出所有鍵
print(dict.get('sample',"No")) # 輸出所有鍵

dict = {'Name': 'Zophie', 'Species': 'cat', 'age': 7}
print(dict)
dict['Name'] = 'Bill'
print(dict)
del dict['Name']
print(dict)

dict = {'Name': 'Zophie', 'Species': 'cat', 'age': 7}
for key in dict:
    print(key, dict[key])
    print(f"{key}: {dict[key]}")

for item in dict.items():
    print(item)
    print(f"{item[0]}: {item[1]}")

for key, value in dict.items():
    print(f"{key}: {value}")

