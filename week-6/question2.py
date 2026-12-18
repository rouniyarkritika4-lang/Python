'''Write a program that creates a 2D list having m
number of rows and n number of columns. All
elements in the diagonal should be 0, the
elements above the diagonal should be 1 and the
elements below the diagonal should be -1. Values
for m and n should be taken from the user.'''


m = int(input("Enter number of rows : "))
n = int(input("Enter number of colunm : "))

matrix = []

for i in range(m):
    row = []
    for j in range(n):
        if i == j:
            row.append(-1)                        #diagonal
        elif i < j :
            row.append(0)                        #Above diagonal
        else :
            row.append(1)                        #Below diagonal
    matrix.append(row)

    #Display matrix
    print("\nGenerated Matrix : ")
    for row in matrix:
        for element in row:
            print(element, end=" ")
        print()