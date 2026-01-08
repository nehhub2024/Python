# '''
# 1 for snake
# -1 for water
# 0 for gun
# '''

# computer = -1
# youstr = input("Enter your choice:  ")
# youDic = {"s":1, "w":-1,"g":0}
# reverseDict = {1:"Snake", -1:"Water", 0:"Gun"}

# you = youDic[youstr]  

# print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")

# if(computer == you):
#     print("It's draw")

# else:
#   if(computer==-1 and you==1):
#     print("You win")
#   elif(computer ==-1 and you==0):
#     print("You loose")
#   elif(computer==1 and you==-1):
#     print("You loose")
#   elif(computer ==1 and you==0):
#     print("You win")
#   elif(computer==0 and you==-1):
#     print("You win")
#   elif(computer == 0 and you==1):
#     print("You loose")    
#   else:
#     print("Something,went wrong!")              
    
    
    
'''
1 for snake
-1 for water
0 for gun
'''

import random

computer = random.choice([1, -1, 0])
youstr = input("Enter your choice (s for snake, w for water, g for gun): ")

youDic = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

if youstr not in youDic:
    print("Invalid input")
else:
    you = youDic[youstr]

    print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")

    if computer == you:
        print("It's a draw")
    else:
        if computer == -1 and you == 1:
            print("You win")
        elif computer == -1 and you == 0:
            print("You lose")
        elif computer == 1 and you == -1:
            print("You lose")
        elif computer == 1 and you == 0:
            print("You win")
        elif computer == 0 and you == -1:
            print("You win")
        elif computer == 0 and you == 1:
            print("You lose")
    