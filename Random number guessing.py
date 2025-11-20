# the targted number is given by code
# we have to import random number so we have built in module of random
# import random

# target = random.randint(1,100)

# #it act as the infinite loop upto user guess the right number
# while True:
#     userchoice = input("Guess the number or Quit(Q):")
#     if(userchoice == "Q"):
#         print("You Quit the game")
#         break


#     userchoice = int(userchoice)
#     if(userchoice == target):
#         print("You have guessed the right number")
#         break


#     elif(userchoice<target):
#         print("Your number is smaller than the targeted one, guess again")
    

#     #(userchoice>target)
#     else:
#         print("Your number is bigger than the targeted number,guess again")

# print("------Good Going Honey-------")



# To fix the target number
# target = 45
# secret target number so others won't see
# import getpass
# #we have use(hidden) to hide the target from the oters
# target = int (getpass.getpass("Set the target number(hidden):"))


# #To know the number if attempts in the code
# attempts = 0


# while True:
#     userchoice = input("Guess the number or Quit(Q):")
#     if(userchoice == "Q"):
#         print("You Quit the game")
#         break


#     userchoice = int(userchoice)
#     attempts +=1

    
#     if(userchoice == target):
#         print(f"You have guessed the right number in {attempts} attempts")
#         break
        

#     elif(userchoice<target):
#         print("Your number is smaller than the targeted one, guess again")
    

#     #(userchoice>target)
#     else:
#         print("Your number is bigger than the targeted number,guess again")

# print("------Good Going Honey-------")


# TO SET THE LIMIT OF ATTEMPTS
# it is a normal method

target = int(input("Set the target number (hide from guesser)"))

max_attempts = 4
attempts = 0

while attempts<max_attempts:
    userchoice = input(f"Attempt {attempts+1}/{max_attempts} - Guess the number or Quit(Q):")

    if userchoice == "Q":
        print("You Quit the game")
        break


    if userchoice == target:
        print(f"You have guessed the right number in {attempts} attempts")
        break

    elif int(userchoice):
        print("You have entered the smaller number than the target")

    else:
        print("You have entered the bigger number than the target")

else:
    print(f"Sorry! You lost all the attempts! The correct number was{target}")
