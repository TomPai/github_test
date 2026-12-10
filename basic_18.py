#! /usr/bin/python
#coding=utf-8

score=total=person=0

while True:
    score = int(input(f"enter a score of {person+1} student. Enter '-1' for end input."))
    if score == -1:
        break
    total +=score
    person +=1
if person > 0:
    average =total /person
    print(f"total:{total}, average:{average:.2f}")
else:
    print("no data!")

print("end")

