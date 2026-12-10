#! /usr/bin/python 
#coding=utf-8 

print("---------1--------")

list1 = ['physics', 'chemistry', 1997, 2000];
list2 = [1, 2, 3, 4, 5, 6, 7 ]; 
print("list1[0]: ", list1[0]) 
print("list2[1:5]: ", list2[1:5]) 
tinylist = ['a', 'b', 'c', 'd', 'e'];
print("tinylist * 2: ", tinylist * 2)
print("list1 + tinylist: ", list1 + tinylist)

print("---------2--------")
print("Before updating list1[2]: ", list1)
list1[2] = 2001;
print("After updating list1[2]: ", list1)

print("Before deleting list2: ", list2)
del list2[2];
print("After deleting list2: ", list2)

print("Before appending to list2: ", list2)
list2.append('dddd')
print("After appending list2: ", list2)

print("Before inserting into list2: ", list2)
list2.insert(2, 'eeee')
print("After inserting into list2: ", list2)

for i in range(len(list2)):
    print("list2[", i, "] = ", list2[i])

for e in list2:
    print(e) 

print("len of " + str(len(list2)))    
