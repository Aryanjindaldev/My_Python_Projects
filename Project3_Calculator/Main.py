def add(a, b):
    return a + b
def substract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    else:
        return a / b
def floor_division(a,  b):
    if b == 0:
        return "Cannot divide by zero"
    else:
        return a / b
def power(a, b):
    return a ** b
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)
def square(n):
    return n * n
def cube(n):
    return n * n * n

from datetime import datetime
def history(operation, result):
    file =  open("history.txt", "a") 
    time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    file.write(f"{operation} = {result} | {time}\n")

print("1. Basics operations")
print("2. Advanced operations")
print("3, Show history")
print("4. Deleting history")

type = int(input("Enter type: "))

if type == 1:
    a = float(input("Enter first no.: "))
    b = float(input("Enter second no.: "))

    print("1. Addition")
    print("2. Substraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Floor Division")
    print("6. Power")
    choice_1 = int(input("Enter your choice: "))

    if choice_1 == 1:
        result = add(a, b)
        print(a, "+", b, "=", result)
        history(f"{a} + {b}", result)
    elif choice_1 == 2:
        result = substract(a, b)
        print(a, "-", b, "=", result)
        history(f"{a} - {b}", result)
    elif choice_1 == 3:
        result = multiply(a, b)
        print(a, "x", b, "=", result)
        history(f"{a} x {b}", result)
    elif choice_1 == 4:
        result = divide(a, b)
        print(a, "/", b, "=", result)
        history(f"{a} / {b}", result)
    elif choice_1 == 5:
       result = floor_division(a, b)
       print(a, "//", b, "=", result)
       history(f"{a} // {b}", result)
    elif choice_1 == 6:
        result = power(a, b)
        print(a, "**", b, "=", result)
        history(f"{a} ** {b}", result)
    else:
        print("Invalid Choice") 

elif type == 2:
    n = int(input("Enter a no.: "))
    print("1. Factorial")
    print("2. Square")
    print("3. Cube")
    choice_2 = int(input("Enter your choice: "))

    if choice_2 == 1:
        result = factorial(n)
        print("Factorial result:", result)
        history(f"factorial of {n}", result)
    elif choice_2 == 2:
        result = square(n)
        print("Square result:", result)
        history(f"square of {n}", result)
    elif choice_2 == 3:
        result = cube(n)
        print("Cube result", result)
        history(f"cube of {n}", result)
    else:
        print("Invalid Choice")
elif type == 3:
    with open("project_3_Calculator.py/history.txt", "r") as file:
        history = file.read() 
    if history:
        print("\n======= HISTORY =======")
        print(history)
    else:
        print("\n===== History is empty =====")
elif type == 4:
    with open("project_3_Calculator.py/history.txt", "w") as file:
        pass
        print("\n===== History Deleted Succesfully =====")
else:
    print("Invalid operation")