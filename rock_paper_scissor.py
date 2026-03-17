import random

def computer():
    computer = random.randint(1,3)

    if  computer == 1:
        return "rock"
    elif computer == 2:
        return "scissor"
    elif computer == 3:
        return "paper"

while True:
    comp = computer()
    print("from these \n1. rock \n2. paper \n3. scissor")
    user = input("enter your choice >> ").strip().lower()

    if comp == user:
        print("draw")
    elif  comp == "rock"  and user == "paper":
        print("paper! user  wins")
    elif comp == "paper" and user == "rock":
        print("paper ! ,  computer wins")
    elif comp  == "rock" and user == "scissor":
        print("rock ! computer  won")
    elif comp == "scissor" and user == "rock":
        print("user won")
    elif comp == "paper" and  user == "scissor":
        print("user won")
    elif comp == "scissor" and comp == "paper":
        print("computer  won")
    else:
        print("error occured")