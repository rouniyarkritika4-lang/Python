#get the number of terms from the user
n = int (input("How many Fibonacci numbers do you want? "))

#create the base line
fib_list = [1,1]

if n <= 0:
    print("please enter a positive interger.")
elif n == 1:
    print([1])
elif n == 2:
    print(fib_list)
else:
    #use a for loop to calculate the remainine (n-2) numbers
    for i in range (2, n):

        #calculate the next number : the sum of the last two elements
        #fib_list[-1] is the last item, fib_list[-2] is the second-to-list
        next_val = fib_list[-1] + fib_list[-2]
        fib_list.append(next_val)
    print("The first {n} fibonacci numbers are:")