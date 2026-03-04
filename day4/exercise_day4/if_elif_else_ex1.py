# if, elif, else calculator using +, -, /, *

first_number = float(input("Enter your first number: "))
operator = input("Enter your operator: ")
second_number = float(input("Enter your second number: "))

if operator == "+":
    print(f"\n Final sum: {first_number + second_number}")
elif operator == "-":
    print(f"\n Final difference: {first_number - second_number}")
elif operator == "*":
    print(f"\n Final multiplication: {first_number * second_number}")
elif operator == "/":
    print(f"\n Final division: {first_number / second_number}")
elif operator == "%":
    print(f"\n Final modulo: {first_number % second_number}")
elif operator == "//":
    print(f"\n Int Division: {first_number // second_number}")
else:
    print(f"\nThis isnt a valid operator")
