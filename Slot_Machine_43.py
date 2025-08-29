# PYTHON SLOT MACHINE

import random


def spin_row():
    symbols = ['🍒', '🍉', '🍋', '🔕', '⭐']

    return [random.choice(symbols) for _ in range(3)] # What this is saying is for every iteration in range 3, Return a random symbol


def print_row(row):
    print("****************")
    print(" | ".join(row))# Basically what we are saying here is using the join method we are going to take our iterable which is our list Join each element by a space character.
    print("****************")

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == "🍒":
            return bet * 3
        elif row[0] == '🍉':
            return bet * 4
        elif row[0] =='🍋':
            return bet * 5
        elif row[0] == '🔕':
            return bet * 10
        elif row[0] == '⭐':
            return bet * 20
    return 0


def main():
    balance = 1000

    print("****************************")
    print("Welcome to Slot Machine game")
    print("symbols:  🍒  🍉  🍋  🔕  ⭐ ")
    print("****************************")

    while balance > 0:
        print(f"Current balance: N{balance}")

        bet = input("Enter your BET: ")
        if not bet.isdigit():
            print("Please enter a valid number.")
            continue

        bet = int(bet)
        if bet > balance:
            print("Insufficient balance")
            continue
        if bet <= 0:
            print("Please enter an amount greater than 0.")
            continue

        balance -= bet

        row = spin_row()
        print("Spinning...\n")
        print_row(row)

        payout = get_payout(row, bet)   # <-- Correct indentation

        if payout > 0:                  # <-- Correct indentation
            print(f"HURRAY🤩🤩. You won: N{payout}")
        else:
            print("Sorry, You lost")

        balance += payout               # <-- Also aligned properly

        play_again = input("Would you like to play again? (y/n): ")
        if play_again == 'Y'or play_again == 'y' :
            continue
        else:
            break

    print("*******************************************")
    print(f"GAME OVER-- Your final balance: N{balance}")
    print("*******************************************")



if __name__ == '__main__':
    main()