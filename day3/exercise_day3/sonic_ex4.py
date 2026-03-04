# Greeting the user
print("Welcome to the sonic speed calculator\n")

# Requesting for speed and strength
speed =float(input("What is your speed?: "))
strength = float(input("What is your strength?: "))

# Calculation Process............
sonic_fast1 = pow(strength,2)
sonicfast2 = pow(speed,2)
sonicfast3 = (pow((sonicfast2 / 2),2) + (sonic_fast1 / 2),2)   *2)
# Displaying speed
print(f"\nYour sonic speed is {sonicfast3}\n")