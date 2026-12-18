#write a program to check whether the number is prime number or not

num = int(input("Enter a number: "))

if num <= 1:    #if num is 0,1, or negative it cannot be prime num
    print("Not a prime number")
else:
    for i in range(2, num):
        if num % i ==0:
            print("Not a prime number")
            break
        else:
            print("Prime number")
