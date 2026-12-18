'''Write a Python program that opens a file named data.txt in read mode
and prints its content.'''


with open('txt\\data.txt', 'r' ) as file:
    

    content = file.read()
    print(content)