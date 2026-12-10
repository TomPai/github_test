#! /usr/bin/python
#coding=utf-8
import math

def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    # 只需檢查 6k - 1 和 6k + 1，直到 sqrt(n)
    limit = math.isqrt(n)
    for i in range(5, limit + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False
    return True

print("-------1---------")
print("Prime number in 0..20:", end=" ")
for num in range(0,20):
    if is_prime(num):
        print(num, end=" ")
    else:
        continue
print()
print('end 1') 
print("-------2---------")

for num in range(4,20):
    print(f"num={num}, 2..{int(num**0.5)+1}")
    for i in range(2,int(num**0.5)+1):
        if num%i==0:
            j=num/i
            print(f"{num}={i}*{j:.0f}")
            break    
        else:
            print(f"{num} is prime number!")
            continue
print("end 2")            






