"""
app/calculator/__init__.py

Implements the calculator() REPL (Read-Eval-Print Loop) function.
The REPL continuously reads a command from the user, evaluates it,
prints the result, and loops — until the user types 'exit'.

Supported commands:
    add <a> <b>
    subtract <a> <b>
    multiply <a> <b>
    divide <a> <b>
    exit
"""

from app.operations import addition, subtraction, multiplication, division

# Map command keywords to their corresponding operation functions
OPERATIONS = {
    "add": addition,
    "subtract": subtraction,
    "multiply": multiplication,
    "divide": division,
}


def calculator():
    """Run the interactive calculator REPL."""
    print("Simple Python Calculator")
    print("Commands: add, subtract, multiply, divide, exit")
    print("Usage: <command> <number1> <number2>  (e.g., add 3 5)\n")

    while True:
        # READ
        user_input = input("calc> ").strip()

        # Handle exit
        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        # Split input into parts
        parts = user_input.split()

        # Validate: must have exactly 3 parts
        if len(parts) != 3:
            print("Invalid input. Please use the format: <command> <number1> <number2>")
            continue

        command, num1_str, num2_str = parts[0].lower(), parts[1], parts[2]

        # Validate command
        if command not in OPERATIONS:
            print(f"Unknown command: '{command}'. Supported: add, subtract, multiply, divide")
            continue

        # Validate numbers
        try:
            num1 = float(num1_str)
            num2 = float(num2_str)
        except ValueError:
            print("Invalid input. Please use the format: <command> <number1> <number2>")
            continue

        # EVAL
        try:
            result = OPERATIONS[command](num1, num2)
        except ValueError as error:
            print(f"Error: {error}")
            continue

        # PRINT
        print(f"Result: {result}")
