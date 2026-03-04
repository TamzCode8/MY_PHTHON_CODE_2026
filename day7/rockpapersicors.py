import random

rock = """
      ________
   .-´        `-.
  /   _..---.._   \
 |   /  .----.  \   |
 |  |  |  ROCK  |  | |
 |   \  `----´  /   |
  \   `-._    _.-´  /
   `-._        _.-´
        `------´
"""

paper = """
   _ __   __ _ _ __   ___ _ __ 
| '_ \ / _` | '_ \ / _ \ '__|
| |_) | (_| | |_) |  __/ |   
| .__/ \__,_| .__/ \___|_|   
| |         | |              
|_|         |_|              

"""

scissors = """ 
   _       ,/'
  (_).  ,/'
   _  ::
  (_)'  `\.
           `\.

"""


game_images = [rock, paper, scissors]

user_choice = int(input("What do you choose? type 0 for Rock, 1 for Paper, 2 for Scissors.\nType here: "))
if user_choice >= 0 and user_choice <=2:
    print(f"\nYou chose {game_images[user_choice]}")

# computer choice list
computer_choice = random.randint(0,2)
print(f"\nComputer chose: {game_images[computer_choice]}")

# Creating a draw action in the Game
if user_choice == computer_choice:
    print("\nThe match is a Draw 😂.   Try again.")

# Creating rock beat scissors in the Game.
elif user_choice ==0 and computer_choice ==2:
    print("\nYou Won, Please play again.")
elif computer_choice == 0 and user_choice ==2:
    print("\nComputer Won!")


# Creating Scissors beat Paper in the Game.
elif user_choice ==2 and computer_choice==1:
    print("\nYou Won, Please play again.")
elif computer_choice ==2 and user_choice ==1:
    print("\nComputer Won!")

# Creating Paper beat Rock in the Game.
elif user_choice ==1 and computer_choice ==0:
    print("\nYou Won, Please play again.")
elif computer_choice ==1 and user_choice ==0:
    print("\nComputer Won!")

# not invalid prompting protection from the users.
else:
    print("\n INVALID CHOICE")