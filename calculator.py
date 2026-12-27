def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: cannot divide by zero"
    return x / y

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def calculator():
    while True:
        print("\nOperations: +  -  *  /  (or type 'q' to quit)")
        op = input("Choose an operator: ").strip().lower()

        if op == "q":
            print("Bye!")
            break

        if op not in operations:
            print("Invalid operator.")
            continue

        try:
            num1 = float(input("First number: "))
            num2 = float(input("Second number: "))
        except ValueError:
            print("Please enter valid numbers.")
            continue

        result = operations[op](num1, num2)
        print("Result:", result)

if __name__ == "__main__":
    calculator()
