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
        lines = input("Enter the number of lines to bet on: ")
        if lines.isdigit():
            lines = int(lines)
            if lines > 0:
                break
            else:
                print("Number of lines must be greater than 0.")
        else:
            print("Please enter a number.")

    return lines


def main():
    balance = deposit()
    lines = number_of_lines()

main()