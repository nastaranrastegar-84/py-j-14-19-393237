


import data

def withdraw():
    amount = int(input("Enter amount to withdraw: "))
    if amount <= 0:
        print("Amount must be greater than zero.")
        return
    if amount > data.balance:
        print("Not enough balance.")
        return
    data.balance = data.balance - amount
    print(amount, "Toman withdrawn successfully.")
    print("New balance:", data.balance, "Toman")