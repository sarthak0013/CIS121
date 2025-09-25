MAX_BETS = 3

def deposit():
    while True:
        amount = input("Enter your desired deposit amount: $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("Amount must be greater than 0.")
        else:
            print("Please enter a number.")

    return amount

def number_of_lines():
    while True:
        lines = input("Enter the number of lines to bet on: $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("Amount must be greater than 0.")
        else:
            print("Please enter a number.")

    return amount


def main():
    balance = deposit()

main()