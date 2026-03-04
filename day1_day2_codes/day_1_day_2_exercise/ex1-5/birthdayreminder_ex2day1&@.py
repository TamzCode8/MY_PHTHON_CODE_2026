# Greeting the user

print("Welcome to the birthday reminder")

# Requesting to fill the form
birth_month =input("Please enter the birth month: ")
birth_day = input("Please enter the birth day: (1st - 31st) \n")

print(f"""
----------------------- BIRTHDAY REMINDER ----------------------
Hey your birthday is on {birth_day} of {birth_month}
Thoughts? Do you like it?
""")
