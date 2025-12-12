#!/usr/bin/env python3
"""Simple calculator that performs basic arithmetic operations."""

import sys

def calculate(operation, num1, num2):
    """Perform arithmetic operation on two numbers."""
    if operation == "add":
        return num1 + num2
    elif operation == "subtract":
        return num1 - num2
    elif operation == "multiply":
        return num1 * num2
    elif operation == "divide":
        if num2 == 0:
            raise ValueError("Cannot divide by zero")
        return num1 / num2
    else:
        raise ValueError(f"Unknown operation: {operation}")

def main():
    """Main function to handle command line arguments and execute calculation."""
    # Check if correct number of arguments provided
    if len(sys.argv) != 4:
        print("Usage: calculator.py <operation> <num1> <num2>")
        print("Operations: add, subtract, multiply, divide")
        sys.exit(1)

    operation = sys.argv[1].lower()

    try:
        # Convert arguments to numbers
        num1 = float(sys.argv[2])
        num2 = float(sys.argv[3])

        # Perform calculation
        result = calculate(operation, num1, num2)
        print(result)

    except ValueError as e:
        # Handle invalid numbers or division by zero
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        # Handle any other unexpected errors
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
