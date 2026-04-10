# Simple Calculator
# Write a program that can add, substrate, divide and multiple two number

# Create variable and ask the user to enter two number
num1 = int(input("Enter First number "))
num2    = int(input("Enter Second number "))
operation = input("Choose an operation (+, - , *, /). ")

# Checking the operation and calculate result
if operation == "+":
    result  = num1 + num2
elif operation == "-":
    result  = num1 - num2
elif operation == "*":
    result  = num1 * num2
elif operation == "/":
    result  = num1 / num2
else:
    print("Invalid operation")
    exit()

# Print the calculate result
print(f"\nThe result is {result}")

# Check if result is even or odd number
if result % 2 == 0:
    print(f"{result} is even number")

else:
    print(f"{result} is odd number")