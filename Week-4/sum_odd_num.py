'''Write a program that takes N numbers as input
from a user and puts them in a list. Then the
program should find out the sum of all the odd
numbers and the sum of all the even numbers from
the list.'''

#Ask the user how many numbers they wants to enter
n = int(input("Enter the number of elements: "))

numbers = []

#Take numbers from the user and store in list
for i in range(n):
    num = int(input("Enter the number: "))
    numbers.append(num)

even_sum = 0
odd_sum = 0


#check each number
for num in numbers:
    if num % 2==0:
        even_sum += num
    else:
        odd_sum += num

# display result
print("List of numbers: ", numbers)
print("Sum of Even numbers: ",even_sum)
print("Sum of Odd numbers: ", odd_sum)