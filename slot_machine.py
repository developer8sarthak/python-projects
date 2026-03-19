import random 

def spin():
    symb =  ["🍎", "🍌", "🍇", "🍓", "🍍"]
    results = []

    for symbol in range(3):
        results.append(random.choice(symb))
    
    return results
def print_row(row):
    print("|".join(row))
def payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍎':
            return bet*3
        elif row[0] == '🍌':
            return bet*2
        elif row[0] == '🍇':
            return bet*5
        elif row[0] == '🍓':
            return bet*4
        elif row[0] == '🍍':
            return bet*2
    else:
        return 0
    return 0
def main():
    balance = 100

    print("-----------------")
    print("   slot--game    ")
    print("-----------------|-------|")
    print("symbols : 🍎🍌🍇🍓🍍   |")
    print("--------------------------|")
    while balance > 0:
        print(f"your current balance is : ${balance}")
        bet = input("enter the bet you wanna do on the spin : ")
        if not bet.isdigit():
            print("you you enter the valid input only !")
            continue
        bet = int(bet)
        if bet > balance:
            print("insufficient money found !")
            continue
        if bet <= 0 :
            print("you bet input was very low !")
            continue
        
        balance -= bet


        row  = spin()
        print_row(row)
        pay = payout(row , bet)

        print(f"your payout was : ${pay}")
        balance = balance + pay
        print(f"balance updated : ${balance}")

if __name__ == '__main__':
    main()