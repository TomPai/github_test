#! /usr/bin/python
#coding=utf-8

class Animal():
    def __init__(self,name):
            self.name = name
    def fly(self):
          print(f"{self.name} fly!")

class Bird(Animal):
    def __init__(self,name):            
        self.name = "Red " + name
    def sing(self):
          print(f"{self.name} sing!") 

a = Animal("Eagle")     
print(a.name)      
a.fly()            

b = Bird("Parrot")     
print(b.name)        
b.fly()
b.sing()

