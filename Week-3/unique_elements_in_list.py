'''write a program  that create and prints out a list
containg only the
unique elements from an existing list.
{1, 1, 2, 3, 3, 4, 4, 5, 6, 5, 6} -> {1, 2, 3, 4, 5, 6}'''

numbers = [1, 1, 2, 3, 3, 4, 4, 5, 6, 5, 6]
unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print(unique_numbers)