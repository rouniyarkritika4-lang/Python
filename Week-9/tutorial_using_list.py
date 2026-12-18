def create_file():
    with open("students.txt","w") as f:
        f.write("ID001, Harry, 85\n")
        f.write("ID002, Bob, 78\n")
        f.write("ID003, Shyam, 92\n")
    print("Students.txt created successfully.\n")