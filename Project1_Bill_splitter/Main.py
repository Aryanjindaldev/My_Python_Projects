bill = float(input("Enter your bill: "))
persons = int(input("Enter no of persons: "))
tip = float(input("Enter tip percentage: "))

tip_bill = bill * (tip/100)

total_bill = bill + tip_bill
total_bill_int = int(total_bill)

splitted_bill = int(total_bill_int / persons)

print("\n   TOTAL BILL SPLITTED!!")
print("Your total bill is: $" + str(total_bill_int) + ".00")
print("Your splitted bill per person is: $" + str(splitted_bill) + ".00")