# Greeting the users

print("Welcome to the movie diplay")

# Requesting to fill form
name = input("What is the movies name? ")
fav_actor = input("What is your favorite actor? ")
release_date = input("What is your release date for the movie? ")
fav_scene = input("What is your favorite scene? \n")

print(f"""
----------------------MOVIE DATA DISPLAYED--------------------------------
The name of your movie is {name}
Th name of favorite actor is {fav_actor}
The move was released {release_date}
Your favorite scene is {fav_scene}
""")

