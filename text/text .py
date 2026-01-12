import random
MAX_LINES = 3
MAX_BET = 100
MIN_BET = 1

ROWS = 3
COLS = 3

symbol_count = {
    "A":2,
    "B":4,
    "C":6,
    "D":8
}
symbol_value = {
    "A":2,
    "B":4,
    "C":6,
    "D":8
}
def check_winnings(columns,lines,bet,values):
    winnings = 0
    winnings_lines = []
    for line in range(lines):
        symbol = columns[0][line]
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
        else:
            winnings+=values[symbol]*bet
            winnings_lines.append(line+1)
    return winnings,winnings_lines
def get_slot_machine_spin(rows,cols,symbols):
    all_symbols = []
    for symbols,count in symbols.items():
        for _ in range(count):
            all_symbols.append(symbols)
    columns = []
    for _ in range (cols):
        column = []
        current_symbols = all_symbols[:]
        for _ in range (rows):
            value = random.choice(current_symbols)
            current_symbols.remove(value)
            column.append(value)

        columns.append(column)
    return columns

def print_slot_machine(columns):
    for row in range(len(columns[0])):
        for i,column in enumerate(columns):
            if i != len(columns) - 1:
                print(column[row],end = "|")
            else:
                print(column[row])
def deposit():
    while True:
        amount = input("what do you like to deposit ? $")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("the amount must be greater than 0")
        else:
            print("enter a number")
    return amount

def get_lines():
    while True:
        lines = input("enter the number of lines to bet on (1-" + str(MAX_LINES) +")?")
        if lines.isdigit():
            lines = int(lines)
            if lines > 0 and lines <= MAX_LINES:
                break
            else:
                print("enter a valid number of lines")
        else:
            print("enter a number")
    return lines

def get_bet():
    while True:
        bet = input(f"what do you want to bet on each line between ${MIN_BET} - ${MAX_BET} :$")
        if bet.isdigit():
            bet = int(bet)
            if MIN_BET <= bet <= MAX_BET:
                break
            else:
                print("please enter a valid number of bet")
        else:
            print("enter a number")
    return bet
def spin(balance):
    lines = get_lines()
    while True:
        bet = get_bet()
        if bet > balance:
            print(f"you do not have enough balance to bet,your current balance is {balance}")
        else:
            break
    total_bet = bet * lines
    print(f"you are betting ${bet} on {lines}lines,total bet is equal to ${total_bet}")
    print(f"your balance:${balance},your lines: {lines},your bet:{bet}")
    slot = get_slot_machine_spin(ROWS,COLS,symbol_count)
    print_slot_machine(slot)
    winnings,winnings_lines = check_winnings(slot,lines,bet,symbol_value)
    print(f"you won ${winnings}")
    print("you won on lines:",*winnings_lines)
    return winnings - total_bet
def main():
    balance = deposit()
    while True:
        print(f"Current balance is ${balance}")
        answer = input("press enter to spin(q to quit)")
        if answer == "q":
            break
        balance+=spin(balance)
    print(f"you left {balance}")
main()