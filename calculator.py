# Simple Calculator
# This program takes two numbers and an operator from the user,
# performs the requested calculation, and displays the result.

def main():
    print("=== Simple Calculator ===")

    # Get the first number from the user and convert it to a float
    num1 = float(input("Enter the first number: "))

    # Get the operator from the user
    operator = input("Enter an operator (+, -, *, /): ")

    # Get the second number from the user and convert it to a float
    num2 = float(input("Enter the second number: "))

    # Perform the calculation based on the operator
    if operator == "+":
        # Addition
        result = num1 + num2
    elif operator == "-":
        # Subtraction
        result = num1 - num2
    elif operator == "*":
        # Multiplication
        result = num1 * num2
    elif operator == "/":
        # Division — check for division by zero before dividing
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            return
        result = num1 / num2
    else:
        # The operator entered is not one of the four supported ones
        print(f"Error: '{operator}' is not a valid operator. Please use +, -, *, or /.")
        return

    # Display the result
    print(f"{num1} {operator} {num2} = {result}")

# Run the main function when the script is executed directly
if __name__ == "__main__":
    main()
