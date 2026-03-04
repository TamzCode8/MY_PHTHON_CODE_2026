# Greeting the user

print("Welcome! Lets get started with your recipie!\n")

# Requesting to fill the form

result =input("What would you like to make?")
cooking_time = input("How long would you like to cook for?")
difficulty = input("How difficulty would you like?\n")

print(f"""
--------------------------------COOKING DETAILS-------------------------------------
Difficulty: {difficulty}
Cooking time: {cooking_time}
You are making: {result}
""")
