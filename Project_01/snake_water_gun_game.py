import random

'''
Docstring for Project_01.snake_water_gun_game

1 for snake
-1 for water
0 for gun
'''

computer = random.choice([-1,0,1])
youstr = input("Enter your choice: ")
youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

you = youDict[youstr]

# by now we have 2 numbers (variables), you and computer

print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")

if(computer == you):
    print("It's a draw!")

else:

 if(computer == -1 and you == 1):
    print("You win!")

 elif(computer == -1 and you == 0):
    print("You lose!")

 elif(computer == 1 and you == -1):
    print("you lose!")

 elif(computer == -1 and you == 0):
    print("You win!")

 elif(computer == 0 and you == -1):
    print("You win!")

 elif(computer == 0 and you == 1):
    print("You lose!")

 else:
    print("Something went wrong!")