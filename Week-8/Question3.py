'''Write a Python program that opens a file named log.txt in append mode
and adds the line "New entry added". Explain whether the existing
content is affected'''

with open('log.txt','a') as file:


    content = file.write("New entry added")
    print(content)

with open('log.txt') as file:
    print(file.read)
