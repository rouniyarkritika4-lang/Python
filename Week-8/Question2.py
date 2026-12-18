'''Write a Python program that opens a file named output.txt in write mode
and writes "Hello, World!" into it. Explain what happens if the file
already exists.'''


with open('txt\\output.txt','w') as file:

    content = file.write("Hello World")
    print(content)



    #wrong xa