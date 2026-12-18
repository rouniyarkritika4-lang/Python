'''write a program that takes input from the user as '''




def sum_of_digits(number_string):
    total = 0

    for char in number_string:
        if char.isdigit():          # Check if the character is a digit
            total += int(char)      # Convert the character to an integer and add to total

    return total

#main program
num_str = input("Enter a string of numbers: ")

result = sum_of_digits(num_str)

print("Sum of digits: ", result)