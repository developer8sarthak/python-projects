import random


print("this is a numebr guesing game : >> ")
print("------------------------------------")

score = 0
while True:
    number = random.randint(1,100)
    print("you can guess the numbere as many times your want ")
    guess = int(input("enter your guess , between 1 to 100 >> "))

    if guess == number :
        print("your guess was  correct ")
        print("=1")
    elif  guess == ' ':
        print("enter something")
    else:
        print("your guess was  wrong")
    
    exits = input("enter  exit if you want to exit : >> ").lower()
    if exits == "exit":
        break
print(f"your score was {score}")