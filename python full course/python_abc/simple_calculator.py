# Simple Calculator

# Create variable and ask the user to enter two number
num1 = float(input("Enter First number "))
num2    = float(input("Enter Second number "))
operation = input("Choose an operation (Add, Subtract, Multiply and Divide). ")

if operation == "+":
    result  = num1 + num2
    print(f"The result is {result}")
elif operation == "-":
    result  = num1 - num2
    print(f"The result is {result}")
elif operation == "*":
    result  = num1 * num2
    print(f"The result is {result}")
elif operation == "/":
    result  = num1 / num2
    print(f"The result is {result}")
else:
    print("Invalid operation")
