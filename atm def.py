



from balance_func import check_balance
from deposit_func import deposit
from withdraw_func import withdraw
from transfer_func import transfer

def main():
    while True:
        menu = input("1. Check Balance  2. Deposit  3. Withdraw  4. Transfer  5. Exit: ")

        match menu:
            case "1":
                check_balance()
            case "2":
                deposit()
            case "3":
                withdraw()
            case "4":
                transfer()
            case "5":
                print("Thank you for using the ATM. Goodbye!")
                break
            case _:
                print("Invalid choice. Please try again.")

