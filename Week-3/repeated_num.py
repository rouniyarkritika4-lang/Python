# write a program to count repeated numbers
'''Write a Python program that:
In the given list :
[1,2,6,4,5,7,6,7,8,1,4,5]
• Counts how many times each number appears.
• Displays only the numbers that are repeated
(appear more than once), and how many times
they appear.'''


#solution no- 1
'''numbers = [1, 2, 2, 3, 2, 4, 5, 1, 3, 5]

num = int(input("Enter a number to count: "))

count = numbers.count(num)

print("The number", num, "is repeated", count, "times")'''


#solution no -2
numbers = [1,2,6,5,3,7,8,1,4,5,6,7]

checked =[]

print("Repeated numbers and their counts: ")

for  num in numbers:
    if num not in checked:
        checked.append(num)

        count = numbers.count(num)

        if count > 1:
            print(num, "appears", count, "times")

