# Logical Operators ---- Evaluate multiple conditions (OR, AND, NOT)
#        OR - atleast one condition must be true
#        AND - Both Conditions must be True

age = float(input("What is your age? "))
weather = bool(input("Do you have a weather (True/False) condition? "))
temperature = float(input("What is your temperature? "))

if age <= 10 or weather == False or temperature >= 40:
    print("\nStay Indoor please citizen of Good Behaviour.")
else:
    print("go out")