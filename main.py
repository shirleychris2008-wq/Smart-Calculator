from operations import add, subtract, multiply, divide
while True:

    print("\n===== SMART CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Choose an operation: ")

    if choice == "5":
        print("Thank you for using Smart Calculator!")
        break

    elif choice not in ["1", "2", "3", "4"]:
        print("Invalid choice!")
        continue

    try:
        number1 = float(input("Enter first number: "))
        number2 = float(input("Enter second number: "))

        if choice == "1":
            print("Result:", add(number1, number2))

        elif choice == "2":
            print("Result:", subtract(number1, number2))

        elif choice == "3":
            print("Result:", multiply(number1, number2))

        elif choice == "4":
            print("Result:", divide(number1, number2))

    except ValueError:
        print("Please enter valid numbers!")