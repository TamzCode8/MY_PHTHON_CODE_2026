from random import choice

print("Welcome back Hunter.")
name=input("Please enter your name: ")
start1 = input(f"\nHey {name}, wanna play the Hunter Game in treasure island:y for YES, n for NO?").lower()



if start1 == "y":
    print(f"welcome Hunter {name} to zono 🌳 forest.")
    choce1 = input("\nChoose between Dog 🐕 and monkey 🦧: ").lower()
    if choce1 == "dog":
        choice2 = input("follow the dog🐕, R ➡️for right, L ⬅️for left: ").upper()
        if choice2 == "L":
            choice3 = input(f"hunter {name}, you found the treasure 🚪Door, O for 👐🏾open, K 👊for knock, W 🧍🏾‍♂️for wait: ").upper()
            if choice3 == "K":
                choice4 = input("👨🏾‍🦳who are you? H 🧥for Hunter, F🧭🔎 for Finder: ").lower()
                if choice4 == "h":
                    print("You Got 🔪killed, by the coven 🧙🏾‍♀️witches and 🧙🏾‍♂️wizard,Game over.")
                else:
                    choice6 = input("choose between, 💰COLLECT or ❌REJECT or 🥺🙏🏾PLEAD: ").lower()
                    if choice6 == "collect":
                        print("\nGame over❌😂❌, Fela Baboon.Lazy finder.")
                    elif choice6 == "reject":
                        print("\n Congratulations, you rejected to Accept the Tresure BOX.")
                        print(f"hey {name}, Call Mr Nathaniel for your Zero Reward.")
                        print("\nYou played with expectation. Be smarter, Next Time.")
                        print("I'm the Deep-Master.")
                    else:
                        print("\nGame over❌😂❌, Fela Baboon.Lazy finder...Got you.")
            elif choice3 == "O":
                print("\nThe Beast caught you, You're greed, not all door are meant to be open.")
                choice5 = input("choose ...Sword or Run:\n Tam").capitalize()
                if choice5 == "Sword":
                    print("You sword fell into the dragon pit😆😆.")
                else:
                    print("\nNO Way🌌, play again🔁.")
            else:
                print("\nThe flood🌊 made you drown, Game over❌😂❌.")
        else:
            print("\nyou fall into a lagoon, and Can't come out. Game over❌😂❌.")
    else:
        print("\nThe monkey🐒 killed you, Game over❌😂❌")
else:
    print("\nhank you for not playing. Goodbye!")