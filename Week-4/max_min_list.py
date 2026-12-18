'''Write a program that takes N number of integers as
input and puts them in a list. Then it should find out
the maximum and minimum number from the list
and print them out. The whole list must also be
printed out.
(Hint: Assume that the first element of the list is
maximum/minimum element, then iterate through
the list comparing the assumed value with every
other element to find the maximum and minimum
value)'''


#Ask the user number
n = int(input("Enter the number of elements: "))

numbers = []

#Take the  number of user and make them in list
for i in range(n):
    num = int(input("Enter the integers number: "))
    numbers.append(num)

# assume the first elements is both max and min
max_num = numbers[0]
min_num = numbers[0]

for num in numbers:
    if num > max_num:
        max_num = num
    if num < min_num:
        min_num = num

# Print results
print("The list is:", numbers)
print("Maximum number:", max_num)
print("Minimum number:", min_num)