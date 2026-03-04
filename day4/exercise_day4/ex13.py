# Asking for details
temp =int(input("\nWhat is the temperature?: "))
weather = (input("\nWhat is the weather(Sunny,Rainy,Snowy,?): ")).lower()

if weather =="sunny":
    print("\nPut on Sunscreen.")
elif weather =="rainy":
    print("\nTake an umbrella outside.")
elif weather =="snowy":
    print("\nWear a Coat.")
else:
    print("\nStay Indoors.")
