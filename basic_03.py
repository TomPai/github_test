#! /usr/bin/python 
#coding=utf-8 
import math
print("1"+".."*10)
name="Hello World2"
score = 80
print(type(name))
print(type(score))
print(name+" score is "+str(score))
print(name,score)
print("test1")
print(name,score,sep="&",end=" ")
print("test2")
print(name,score,sep="&",end="\n")
print("test3")

print("2"+".."*10)
print("%s score is %d"%(name,score))
print("PI=%f"%(math.pi))
print("PI=%10.2f"%(math.pi))
print("PI=%-10.2f"%(math.pi))
print("{} score is {}".format(name,score))
print("PI={:10.3f}".format(math.pi))
print("PI={:6.0f}".format(math.pi))
print("PI={:.3f}".format(math.pi))
print(f"{name} score is {score}")
print(f"PI={math.pi:.3f}")
###################################
###################################
###################################
