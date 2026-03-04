# Elif = perform the next code after

age = float(input("Enter your age: "))

if age < 18:
    print("You are young.")
elif age>18:
    print("You are old.")
elif age == 18:
    print("You are an adult.")
else:
    print("You haven't been born yet.")