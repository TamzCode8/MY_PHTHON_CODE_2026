# Logical Operators ---- Evaluate multiple conditions (OR, AND, NOT)
#        AND - Both Conditions must be True

age = float(input("What is your age? "))
weather = bool(input("Do you have a weather (True/False) condition? "))
temperature = float(input("What is your temperature? "))

if age >= 18 and weather == True and temperature <= 30:
    print("\nWhat a 😂 GOOD DAY you can go outside to have Fun.⛱️")
else:
    print("\nStay 🔐 Indoor 🙏🏾 please citizen of Good Behaviour.")