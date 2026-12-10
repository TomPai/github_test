#! /usr/bin/python
#coding=utf-8

class Emp:
    def __init__(self):
        self.salary=0
    def set_salary(self,salary):
        if(salary>40000):
            self.salary = 40000
        else:
            self.salary = salary
    def showSal(self):
        print(f"salary={self.salary}")

class Man(Emp):
    def __init__(self):
        super().__init__()
        self.bouns = 0
    def set_salary(self, salary): #override
        if(salary>60000):
            self.salary = 60000
        else:
            self.salary = salary
    def showSal(self):            #override
        print(f"salary={self.salary + self.bouns}") 

e = Emp()
e.set_salary(50000) 
e.showSal()

m = Man()
m.set_salary(70000) 
m.bouns=2000
m.showSal()