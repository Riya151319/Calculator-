history = []   # history store करायला list

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Division by zero"

while True:
    print("\n🧮 Calculator Menu")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. View History")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice in ["1", "2", "3", "4"]:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            result = add(num1, num2)
            operation = f"{num1} + {num2} = {result}"

        elif choice == "2":
            result = subtract(num1, num2)
            operation = f"{num1} - {num2} = {result}"

        elif choice == "3":
            result = multiply(num1, num2)
            operation = f"{num1} * {num2} = {result}"

        elif choice == "4":
            result = divide(num1, num2)
            operation = f"{num1} / {num2} = {result}"

        print("Result:", result)
        history.append(operation)

    elif choice == "5":
        print("\n📜 Calculation History")
        if not history:
            print("No history available")
        else:
            for h in history:
                print(h)

    elif choice == "6":
        print("👋 Calculator बंद झाला")
        break

    else:
        print("Invalid choice ❌")
