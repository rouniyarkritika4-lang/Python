'''Write a Python program that opens file.txt in r+ mode, reads the
content, and then overwrites the beginning with "Start". What happens to
the original content?'''


with open('txt\\file.txt','r+') as file:

    content = file.read()
    print("Original content: ",{content})

    print(file.tell())
    file.seek(0)

    
    file.write("Start")