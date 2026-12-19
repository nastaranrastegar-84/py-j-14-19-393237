



import data

def transfer():
    account = input("Enter destination account number: ")
    amount = int(input("Enter amount to transfer: "))
    if amount <= 0:
        print("Amount must be greater than zero.")
        return
    if amount > data.balance:
        print("Not enough balance.")
        return
    data.balance = data.balance - amount
    print(amount, "Toman transferred to account", account)
    print("New balance:", data.balance, "Toman")