answer = input("Do you want to play this game ? [YES/NO] :")

if answer == "yes":
    print("Welcome to the game! ")
    answer = input("Do you want to jungle or cave? [Jungle/Cave]")
    if answer == "jungle" :
        print("You will see the hungry tiger ...Tiger will eat you")
    elif answer == "cave":
        print("You will see the bear in front of the cave")
        answer = input("Do you want to fight with the bear? [YES/NO]")
        if answer == "YES" :
            print("Bear is too much strong ! You loss the game")
        else:
            print("You are still alive.....")

else:
    print("Game closed !!!")