'''write  a code that reverse the number
{5, 4, 3, 2, 1} -> {1, 2, 3, 4, 5}'''


numbers = [5, 4, 3, 2, 1]
reversed_list = []

for i in range(len(numbers)-1, -1, -1):
    reversed_list.append(numbers[i])

print(reversed_list)