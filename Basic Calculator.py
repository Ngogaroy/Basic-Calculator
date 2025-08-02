def calculator():
    """
    A basic calculator program that performs addition, subtraction,
    multiplication, or division on two numbers.
    """
    try:
        # Get the first number from the user
        num1 = float(input("Enter the first number: "))
        
        # Get the second number from the user
        num2 = float(input("Enter the second number: "))
        
        # Get the desired operation from the user
        operation = input("Enter an operation (+, -, *, /): ")
        
        # Perform the calculation based on the operation
        if operation == '+':
            result = num1 + num2
            print(f"{num1} + {num2} = {result}")
        elif operation == '-':
            result = num1 - num2
            print(f"{num1} - {num2} = {result}")
        elif operation == '*':
            result = num1 * num2
            print(f"{num1} * {num2} = {result}")
        elif operation == '/':
            if num2 != 0:
                result = num1 / num2
                print(f"{num1} / {num2} = {result}")
            else:
                print("Error: Division by zero is not allowed.")
        else:
            print("Invalid operation. Please enter +, -, *, or /.")
            
    except ValueError:
        print("Invalid input. Please enter valid numbers.")

# Run the calculator program
calculator()