try:
    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))

    print("What kind of operation do you want to perform. Press + for addition\nPress - for subtraction\nPress / for division\nPress * for multiplication")

    o = input("Enter operation: ")
    match o:
        case "+":
            print(f"The result is: {a + b}")
        case "-":
            print(f"The result is: {a - b}")
        case "*":
            print(f"The result is: {a * b}")
        case "/":
            print(f"The result is: {a / b}")
        case _:
            print("There was an error")
except Exception:
    print("Enter valid values for a and b")