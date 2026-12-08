n = int(input("Enter no. of students: "))
data = {}
i = 1
while i <= n:
    name = input("Enter student "+ str(i)+ " name: ")
    marks_10th = float(input("Enter student "+ str(i)+ " 10th marks: "))
    marks_12th = float(input("Enter student "+ str(i)+ " 12th marks: "))
    account_no = int(input("Enter student "+ str(i)+ " account no: "))
    saving_in_account = int(input("Enter student "+ str(i)+ " account savings: "))
    data.update({"student " + str(i) :{ 
                 "name" : name,
                 "10th marks": marks_10th,
                 "12 marks": marks_12th,
                 "account no" : account_no,
                 "saving in account" : saving_in_account }})
    i += 1
    
print(" ")

for student, details in data.items():
        old_saving = details["saving in account"]
        if (details["10th marks"] >= 90) and (details["12 marks"] >= 90):
            print(details["name"], "is eligible for $1,00,000.0")
            print("saving in account is $"+ str(details["saving in account"]))
            details["saving in account"] += 100000.00
            if old_saving != details["saving in account"]:
                 print("Scholarship credited successfully!!!")
            else:
                 print("Scholarship did not credited successfully!!!")
            print("Updated saving in account become $" + str(details["saving in account"]), "\n")
        elif (details["10th marks"] >= 80) and (details["12 marks"] >= 80):
            print(details["name"], "is eligible for $50,000.0")
            print("saving in account is $"+ str(details["saving in account"]))
            details["saving in account"] += 50000.00
            if old_saving != details["saving in account"]:
                 print("Scholarship credited successfully!!!")
            else:
                 print("Scholarship did not credited successfully!!!")
            print("Updated saving in account become $" + str(details["saving in account"]), "\n")
        elif (details["10th marks"] >= 60) and (details["12 marks"] >= 60):
            print(details["name"], "is eligible for $25,000.0")
            print("saving in account is $"+ str(details["saving in account"]))
            details["saving in account"] += 25000.00
            if old_saving != details["saving in account"]:
                 print("Scholarship credited successfully!!!")
            else:
                 print("Scholarship did not credited successfully!!!")
            print("Updated saving in account become $" + str(details["saving in account"]), "\n")
        else:
             print(details["name"], "is not eligible for any scholarship")
             