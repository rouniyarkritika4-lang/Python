'''Write a program that takes as input the names
and marks obtained on a certain subject of N
students. Then the data must be stored in a
dictionary with the names as keys and marks as
values.
Then find out the highest, lowest and average
marks obtained and print them out.'''

n = int(input("Enter number of studenets : "))

students = []

#Input
for i in range(n):
    name = input("Enter your name : ")
    score = float(input("Enter score : "))
    