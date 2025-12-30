def add(x, y):
    return x + y
def subtract(x, y):
    return x - y
def multiply(x, y):
    return x * y
def devide(x, y):
    if y == 0:
        return "Cannot devide by zero"
    return x / y

def calculator():
    print("Welcome to our basic calculator!")
    while True:
        try:
            num1 = float(input("Enter the first number: "))
            operator = input("Choose '+', '-', '*', '/' or 'q' to quit")
            if operator == 'q':
                break
            num2 =  float(input("Enter the second number: "))
            if operator == '+':
                print(f"Result: {add(num1, num2)}")
            if operator == '-':
                print(f"Result: {subtract(num1, num2)}")
            if operator == '*':
                print(f"Result: {multiply(num1, num2)}")
            if operator == '/':
                print(f"Result: {devide(num1, num2)}")
        except ValueError:
            print("Error! Please enter a number!")
calculator()