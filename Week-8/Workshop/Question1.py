def manage_student_grades():
    student_data = {
        "Kritika" : 78,
        "Renuka" : 89,
        "Sita" :90,
        "Bod" :67
    }


    #this line of code create a file
    file_name = "grade.txt"

    with open(file_name,"w") as f:
        print(f"Writing data to {file_name}...")
        for name, grade in student_data.items():
            f.write(f"{name},{grade}\n")
        print("Data written successfully")


    total_grade = 0
    num_students = 0
    read_student_data = {}

    #this line of code write the grade in the file
    with open(file_name,"r") as fileread:
        print(f"\nReading data from {file_name}...")
        for line in fileread:
            name,grade_str = line.strip().split(',')
            grade = int(grade_str)
            read_student_data[name] = grade
            total_grade+=grade
            num_students+=1
        print("Data read succeessfully")

    if num_students>0:
        average_grade = total_grade/num_students
        print("\n-----Student Grades------")
        for name,grade in read_student_data.items():
            print(f"{name} : {grade}")
        print(f"\nAverage Grade: {average_grade: .2f}")
    else:
        print("\nNo student data found or processsed.")

manage_student_grades()



    
