import random

randomnumber = random.randrange(1,200)
userInput = int(input("Guess the number :"))

if userInput == randomnumber :
     print("The is the number")
elif userInput < randomnumber :
     print("The number is too low")
     print("The number is :",randomnumber)
else:
    print("The number is too High")
    print("The number is :",randomnumber)


