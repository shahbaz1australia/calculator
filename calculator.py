def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero!")
    return x / y

def power(x, y):
    return x ** y

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def display_menu():
    print("\n" + "="*40)
    print("         CALCULATOR MENU")
    print("="*40)
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (^)")
    print("6. Exit")
    print("="*40)

def main():
    print("Welcome to the Python Calculator!")

    while True:
        display_menu()

        try:
            choice = input("Enter your choice (1-6): ").strip()

            if choice == '6':
                print("\nThank you for using the calculator. Goodbye!")
                break

            if choice not in ['1', '2', '3', '4', '5']:
                print("Invalid choice! Please select a number between 1-6.")
                continue

            num1 = get_number("Enter first number: ")
            num2 = get_number("Enter second number: ")

            operations = {
                '1': (add, '+'),
                '2': (subtract, '-'),
                '3': (multiply, '*'),
                '4': (divide, '/'),
                '5': (power, '^')
            }

            operation_func, operation_symbol = operations[choice]

            try:
                result = operation_func(num1, num2)
                print(f"\nResult: {num1} {operation_symbol} {num2} = {result}")
            except ValueError as e:
                print(f"\nError: {e}")

            input("\nPress Enter to continue...")

        except KeyboardInterrupt:
            print("\n\nOperation cancelled. Goodbye!")
            break
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()