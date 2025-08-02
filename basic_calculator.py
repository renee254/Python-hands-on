# ask user for input
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number:"))

#ask user for operation
opperation = input("Enter operation(+, -, *, /): ")

#perform operation
if operation == '+' : # type: ignore
    result = num1 + num2
    print(f"{num1} +{num2} = {result}")
elif operation == '-': # type: ignore
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
elif operation == '*': # type: ignore
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
elif operation == '/': # type: ignore
    if num2 !=  0:
     result = num1 / num2
    print(f"{num1} / {num2} = {result}")
else:
    print("Invalid operation.")