#function to check if password contains a number
def has_number(password):
    for char in password:
        if char.isdigit():
            return True
        return False
    

#function ti check if password contans a special char
def has_special_char(password):
    special_char="!@#$%^&*()_+=[]{ }\|:';.<>?/-"

    for char in password:
        if char in special_char:
            return True
        return False
    
#open the input file
with open("passwords.txt", "r") as file:
    passwords= file.readlines()

#open output file for weak password
with open("weak.txt","w") as file:
    for password in passwords:
        passwords = password.strip() #remove newlines



        #check conditions
        if (len(password) < 8 or
            not has_number(password) or
            not has_special_char(password)):

            weak_file.write(password +"\n")

print("Weak passwords saved successfully.")
