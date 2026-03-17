import time

print("Hello! This is a choice-based game where your decisions")
print("determine whether you survive or meet a grim end.")
print("-----")
print("You are standing at a river diversion path.")

lr = input("Wanna go left or right? (left/right) >> ").lower()

if lr == "left":
    print("You choose the left side...")
    time.sleep(1)
    print("You have been traveling for 3 hours.")
    time.sleep(1)
    print("There is a small, flickering lamp inside a house by the river.")
    
    choice = input("Wanna go in the house? (y/n) >> ").lower()
    
    if choice == "y":
        print("\nAn old man greets you: 'Hello mister, you seem very weak, wanna rest?'")
        rest = input("Accept his offer? (y/n) >> ").lower()
        if rest == "y":
            print("The tea he gave you was poisoned! You never woke up. Game Over.")
        else:
            print("You politely decline. He gives you a map instead! You find your way home.")
            print("VICTORY!")
            
    elif choice == "n":
        print("\nYou keep walking along the river. Night falls, and you lose the trail.")
        print("You are lost in the wilderness. Game Over.")
    else:
        print("Invalid choice. You tripped into the river in your confusion.")

elif lr == "right":
    print("\nYou choose the right side... the path is steep and rocky.")
    time.sleep(1)
    print("You encounter a broken bridge over a deep ravine.")
    
    bridge = input("Do you try to 'jump' or 'climb' down? >> ").lower()
    
    if bridge == "jump":
        print("You didn't make it. It was further than it looked! Game Over.")
    elif bridge == "climb":
        print("It's a long way down, but you find a hidden cave at the bottom.")
        print("Inside the cave is a chest full of gold! You're rich!")
        print("VICTORY!")
    else:
        print("You stood still for too long and a mountain lion spotted you. Game Over.")

else:
    print("That wasn't an option. You wandered in circles until you collapsed.")