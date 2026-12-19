


import data

def deposit():
    amount = int(input("Enter amount to deposit: "))
    if amount <= 0:
        print("Amount must be greater than zero.")
        return
    data.balance = data.balance + amount
    print(amount, "Toman deposited successfully.")
    print("New balance:", data.balance, "Toman")