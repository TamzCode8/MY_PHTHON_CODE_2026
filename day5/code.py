# Calculator

print("Welcome To My Calculator!")

first_number=float(input("Please enter your first number: "))
second_number=float(input("Please enter your second number: "))
operation=input("Please enter your operation: ")

#Process
if operation=="+":
    print(f"Final answer:{first_number+second_number}")
elif operation=="-":
    print(f"Final answer:{first_number-second_number}")
elif operation=="*":
    print(f"Final answer:{first_number*second_number}")
elif operation=="/":
    print(f"Final answer:{first_number/second_number}")
else:
    print("INVALID OPERATION")






