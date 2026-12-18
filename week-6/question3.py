'''Write a program to store the values of the matrix
given below in a 2D list. Then calculate the sum of
the diagonal elements, the sum of all elements
above the diagonal and the sum of all the
elements below the diagonal. Also find out the
max and min element from the matrix.'''


A = [[1, 2, 3],[8, 9, 4],[7, 6, 5]]

#Matrix A
diag = 0
above = 0
below = 0

max_val = A[0][0]
min_val = A[0][0]

for i in range(len(A)):
    for j in range(len(A[i])):
        if i == j:
            diag += A[i][j]
        elif i < j:
            above += A[i][j]
        else:
            below += A[i][j]

        if A[i][j] > max_val:
            max_val = A[i][j]
        if A[i][j] < min_val:
            min_val = A[i][j]
        
print("Matrix A : ")
print("Diagonal sum = ", diag)
print("Above Diagonal sum = ", above)
print("Below Diagonal sum = ",below)
print("Maximum value = ",max_val)
print("Minimum value = ",min_val)


