# calculator.py

#Function for Addition of two numbers

def add(x, y):
    return x + y

# Function for Subtraction of two numbers
def subtract(x, y):
    return x - y

# Function for Multiplication of two numbers
def multiply(x, y):
    return x * y

# Function for Division of two numbers
def divide(x, y):
    """Returns the result of dividing x by y, or an error message if y is zero."""
    if y != 0:
        return x / y
    else:
        return "Error! Division by zero is not allowed."
    
    # Display operation options
def display_operations():
    print("Welcome to Simple Calculator")
    print("...............")
    print("Select operation:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")

# Get user input
display_operations()
choice = input("Enter choice (1/2/3/4): ")

# Get numbers from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Perform operation based on user choice
if choice == '1':
    print(f"{num1} + {num2} = {add(num1, num2)}")
elif choice == '2':
    print(f"{num1} - {num2} = {subtract(num1, num2)}")
elif choice == '3':
    print(f"{num1} * {num2} = {multiply(num1, num2)}")
elif choice == '4':
    print(f"{num1} / {num2} = {divide(num1, num2)}")
else:
    print("Invalid input")