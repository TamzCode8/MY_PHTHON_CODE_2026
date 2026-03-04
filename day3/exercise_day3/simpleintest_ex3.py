# Greeting the user
print("Hello! Lets calculate your simple interest!\n")

# Requesting for simple interest stats
p =float(input("What is your principle?:"))
r =float(input("What is your rate?:"))
t = float(input("What is your time?:"))

# Calculation Process...
si =( (p * r * t) /100)

# Displaying Simple Intrest
print(f"\nYour Simple Intrest is {si}")

