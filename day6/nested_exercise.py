print("Welcome Miner.")

name = input("Please enter your name: ")
start = input("Do you want to play in the mine? Y for yes, N for no: ").lower()

if start == "y":
    start1 = input(
        f"Hello miner {name}. You find stone. "
        "B to blow up stone, M to mine: "
    ).lower()

    if start1 == "b":
        print("The bomb blew you up. Game Over.")
    elif start1 == "m":
        choice1 = input(
            "You found the diamond! "
            "C to collect, I to reject, G to end the game: "
        ).lower()

        if choice1 == "c":
            prank = input(
                "The diamond burnt your hand! "
                "R to revive: "
            ).lower()

            if prank == "r":
                print("You lazy guy, you played with expectation and fell into lava. Game Over.")

        elif choice1 == "g":
            print("Game Over. You played with expectation. Mr Nataniel")
        else:
            print("Invalid choice. Game Over.")
    else:
        print("Invalid action. Game Over.")
else:
    print("Bye!")
