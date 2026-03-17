print("this is a quiz game")

def rules():
    print("--------------------------------")
    print("--6 questions asked")
    print("answer every question ")
    print("--------------------------------")

rules()

print("|--ok here your quiz beguns --|")
score  = 0
q1 = input("1 . what is the best easy programming language ? >> ").strip().lower()
if q1 ==  "python":
    score += 1
    print("your answer  is correct +1")
else:
    print("sorry you answer was wrong +0")
q2 = input("2. who developed the python programming language ?   >> ").strip().lower()
if q2 ==  "guido van rossum":
    print("your answer  is correct +1")
    score += 1
else:
    print("sorry you answer was wrong +0")
q3 = input("3. which chracter is used  for single line comment in python >>").strip().lower()
if q3 ==  "#":
    print("your answer  is correct +1")
    score += 1
else:
    print("sorry you answer was wrong +0")
q4 = input("4 . which function is used to get information from the user ? >>  ")
if q4 ==  "input()" or  q4 == "input":
    print("your answer  is correct +1")
    score += 1
else:
    print("sorry you answer was wrong +0")
q5 = input("5 . what is the file extention for using the python   ? >> ").strip().lower()
if q5 ==  "py"  or q5 == ".py":
    print("your answer  is correct +1")
    score += 1
else:
    print("sorry you answer was wrong +0")
q6 = input("6. how do you define a function in python ? >>").strip().lower()
if q6 ==  "def":
    print("your answer  is correct +1")
    score += 1
else:
    print("sorry you answer was wrong +0")


print("--------------------------")
print("the quiz ends _____")
print(f"the score is :  {score}/6 " )
print("--------------------------")
print("this gaem is finally developed")