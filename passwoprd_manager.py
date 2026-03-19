master_pass = input("enter the master password for the pass management >>")
def view():
    with open('password.txt' , 'r') as f:
        for line in f.readlines():
                print(line)
def add():
    name = input("Name of the account : ")
    pwd = input("Enter the password :")

    with open("password.txt" , "a") as f:
        f.write(name + "|" + pwd  + "\n")

if master_pass == "hello/tf" :

    while True:
        mode = input("would you like  to add a new pass ? or view the existing ones (view/add) ,\n  q to quit >> ").lower()
        if  mode == "q":
            break
        if mode == "view":
            view()
        elif mode == "add":
            add()
        else:
            print("invalid choice")
            continue
else:
    print("access was denied  becaause your master key was wrong")
