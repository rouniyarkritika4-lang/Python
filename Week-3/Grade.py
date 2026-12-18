'''Write a program that asks the user to enter the name of a
student and marks obtained in any 5 subjects of your choice.
The program should calculate the average marks obtained by
the student and assign the overall grade

The output of the program should include the name of the
student, the marks obtained in the 5 subjects, the average
marks and the overall grade '''

#Asking user there name
name = input("Enter your name: ")

#Input 5 subject marks
sub1 = float(input("Enter marks for Mathematics: "))
sub2 = float(input("Enter marks for Nepali: "))
sub3 = float(input("Enter marks for English: "))
sub4 = float(input("Enter marks for Social Studies: "))
sub5 = float(input("Enter marks for Science: "))

#finding average of the marks
Avg = (sub1 + sub2 + sub3 + sub4 + sub5) / 5

#assigning grade
if 70<= Avg <=100:
    grade = "A"
elif 60<= Avg <=69:
    grade = "B"
elif 50<= Avg <=59:
    grade = "C"
elif 43<= Avg <=49:
    grade = "D"
elif 40<= Avg <=42:
    grade = "E"
else:
    grade = "F"

#display output
print("\n Student Name: ",name)
print("Marks: ")
print("Mathematics: ", sub1)
print("Nepali: ",sub2)
print("English: ", sub3)
print("Social Studies: ",sub4)
print("Science: ",sub5)
print("Average Marks: ",Avg)
print("Overall Grade: ",grade)