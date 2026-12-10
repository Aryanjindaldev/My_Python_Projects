print("1. SIGN IN")
print("2. LOG IN")
choice = int(input("Enter your choice(1-2): "))
spc = "!@#$%^*&"
char = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
num = "1234567890"
already_exist_user = {}

file = open("Project_4_Resgistration_form/users.txt", "r")
for line in file:
        line = line.strip()
        if line:
            username, password = line.split(",")
            username = username.strip()
            password = password.strip()
        already_exist_user[username] = password
file.close()


if choice == 1:
    username = input("Enter a username: ")
    

    for i in spc:
        if i in username:
            print("Special charcter does not allow.!!!")
        else:
            pass
    while username in already_exist_user:
        print("Username already exist try another one !!!")
        username = input("Enter another username: ")
    else:
        pass
    

    password_strength = 0
    password = input("Enter a password: ")
    for i in char:
        if i in password:
            password_strength += 1
    for i in spc:
            if i in password:
                password_strength += 2        
    for i in num:
            if i in password:
                password_strength += 2
    if len(password) >= 8:
         
         password_strength += 1
    while len(password) < 8:
         print("Password must be of 8 characters !!!")
         password = input("Enter another password: ")
    else:
         pass

    if password_strength == 6:
        print("Very Good Strength")
    elif password_strength == 5:
        print("Good Strength")
    elif password_strength == 3:
        print("Low Strength")
    elif password_strength == 1:
        print("Bad Strength")
    else:
         pass

    file = open("Project_4_Resgistration_form/users.txt", "a")
    file.write(username + " , " + password + "\n")
    file.close()

    already_exist_user[username] = password
    print("===== SIGN IN SUCCESSFUL =====")

    

    
elif choice == 2:
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    if username in already_exist_user:
        if already_exist_user[username] == password:
            print("===== LOG IN SUCCESSFUL =====")
        else:
            print("Wrong Password !!!")
    else:
        print("Username Does not exist !!!")
         
else:
    print("INVALID CHOICE")
