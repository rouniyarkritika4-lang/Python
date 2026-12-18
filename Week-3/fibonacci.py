#get the number of terms from the user
n = int (input("How many Fibonacci numbers do you want? "))

#starting values
a = 1
b = 1

if n <= 0:
    print("please enter a positive interger.")
elif n == 1:
    print(a)
else:
    #print the fisrt two numbers manually
    print(a)
    print(b)

    #we already printed 3 numbers, so we loop (n-2) times
    for i in range (n-2):
        #calculate the next numbers
        next_num = a+b
        print(next_num)

        #update a and b for the next iteration
        a = b
        b = next_num