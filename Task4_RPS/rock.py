import random
# creating options
choices = ["rock","paper","scissor"]
# To get input from user
user = input("rock/paper/scissor:")

computer = random.choice(choices) 
print("computer:",computer)

# comparing user and the computer
if user == computer:
    print("tie")
elif user == "scissor" and computer == "paper":
    print("you win")
elif user == "rock" and computer == "scissor":
    print("you win")
elif user == "paper" and computer == "rock":
    print("you win")
else:
    print("you loss")
