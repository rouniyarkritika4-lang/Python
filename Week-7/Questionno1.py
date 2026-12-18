''' Write a function that takes a number N as parameter and returns the summ 
of all the odd numbers from 1 to N.'''

def sum(N):
   
    sum = 0

    for i in range(1, N+1):
        if i % 2 != 0:
            sum += i
            continue
    return sum
 
#for print

num = int(input("Enter a number: "))
sum_of_odd_number = sum(num)
print("Sum of odd number : ", sum_of_odd_number)
        
        










    
