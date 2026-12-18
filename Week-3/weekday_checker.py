'''Write a program that asks the user to input the
           current day of the week,
if it’s a weekday the program should print out
           “Happy weekday! Work hard!”
else the output should be “Enjoy your weekend!”'''


#Ask the user to enter the current day
day = input("Enter the current day of the week: ").lower()

#check if the day is weekday
if day in ["monday", "tuesday", "wednesday", "thursday", "friday"]:
    print("Happy weekday! Work hard!")
else:
    print("Enjoy your weekend")
