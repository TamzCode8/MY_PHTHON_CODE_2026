# Greeting the user
print("Welcome to the superhero selector\n")

# Requesting fo super heros stats
b =float(input("What is your superheros strengh?: "))
c =float(input("how big is your superheros chest?: "))

# calculating stats
superhero = (pow(b,2) + c)

#dis
print(f"\nyour superhero stats is : {superhero}")