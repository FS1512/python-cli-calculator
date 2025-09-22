def add(x, y):
    return x+y

def subtract(x, y):
    return x-y

def multiply(x, y):
    return x*y

def divide(x, y):
    if y==0:
        return "Zero Division Error."
    return x/y

operations = {
    '+': add,
    '-': subtract,
    '*': multiply,
    '/': divide
}

print("Calculator")

while True:
    print('\nSelect an operation')
    print("'+' : Addition")
    print("'-' : Subtraction")
    print("'*' : Multiplication")
    print("'/' : Division")
    print("'exit' : Exit")

    choice = input("Enter your choice: ")
    if choice.lower() == 'exit':
        break

    if choice not in operations:
        print("Invalid operation. Try again.")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        calc_func = operations[choice]
        result = calc_func(num1, num2)

        print(f"Result: {result}")

    except ValueError:
        print("Invalid input. Please enter a number.")
        continue


