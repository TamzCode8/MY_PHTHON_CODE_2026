# Greeting the user

print("Hello! Lets generate your top 3 playlist\n")

# Requesting to fill the form

song1 =input("What is your 1st song? ")
song2 = input("What is your 2nd song? ")
song3 = input("What is your 3rd song? ")
song1author =input("What is your 1st songs author? ")
song2author =input("What is your 2nd songs author? ")
song3author =input("What is your 3rd songs author? \n")

print(f"""
--------------------------MY TOP 3 SONG PLAYLIST-------------
Song1: {song1}
Song1 author : {song1author}
Song2 : {song2}
Song2 author : {song2author}
Song3 : {song3}
Song3 author : {song3author}
""")


