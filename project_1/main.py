
import random

'''
1 = snake
-1 = water
0 = gun
'''

computer = random.choice([1, -1, 0])

youstr = input("Enter your choice: ")

youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "snake", -1: "water", 0: "gun"}

if youstr not in youDict:
    print("Invalid input! Please enter s, w, or g.")

else:
    you = youDict[youstr]

    print(f"Computer chose {reverseDict[computer]}")
    print(f"You chose {reverseDict[you]}")

    if computer == you:
        print("It's a tie!")

    elif you == 1 and computer == -1:
        print("You win!")

    elif you == 1 and computer == 0:
        print("Computer wins!")

    elif you == -1 and computer == 0:
        print("You win!")

    elif you == -1 and computer == 1:
        print("Computer wins!")

    elif you == 0 and computer == 1:
        print("You win!")

    elif you == 0 and computer == -1:
        print("Computer wins!")
