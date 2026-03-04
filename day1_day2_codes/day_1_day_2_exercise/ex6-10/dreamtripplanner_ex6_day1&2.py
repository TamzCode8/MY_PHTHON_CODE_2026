# Greeting the user

print("Welcome! Lets make your dream trip!\n")

# Requesting to fill the form

date_of_flight = input("Please enter your date of flight: ")
transportation = input("Please enter your transportation (Cruise,Plane or Car/Taxi): ")
country = input("Please enter the country you are going to travel to: ")
city = input("Please enter the city you are going to travel to: ")
how_many_people = input("Please enter the number of people you are going to travel with: ")

print(f"""
--------------------------BOARDING PASS----------------
Date of flight: {date_of_flight}
Transportation: {transportation}
Country: {country}
City: {city}
amount of people: {how_many_people}
""")