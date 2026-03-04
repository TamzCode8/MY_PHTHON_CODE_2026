# use a variable and input function to create a user profile

#Greeting the user's
print("Welcome to my student profile generator")

#Requesting to fill the form data
print("Please fill the form below\n")

first_name = input("Please enter your first name: ")
surname = input("Enter your surname: ")
age = input("Please enter your age: ")
grade = input("Please enter your grade: ")
gender = input("Please enter your gender: ")
hobby = input("Please enter your hobby: ")
fav_colour = input("Please enter your favorite colour: ")
home_address = input("Please enter your home address: ")
date_of_birth = input("Please enter your date of birth: ")
state =input("Please enter your state: ")
country = input("Please enter your country: ")

print(f"""
------------------STUDENT PROFILE GENERATOR-----------------
first_name: {first_name}
surname: {surname}
age: {age}
grade: {grade}
gender: {gender}
hobby: {hobby}
favorite colour: {fav_colour}
home address: {home_address}
date_of_birth: {date_of_birth}
state: {state}
country: {country}
""")