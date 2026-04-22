import database
from check import check_balance
from withdraw import withdraw
from deposit import deposit
from statement import show_statement





def atm():
    entered_pin = int(input("Enter your PIN: "))
    
    if entered_pin == database.pin:
        while True:
            print("\n===== ❤️ Welcome to PNB ATM ❤️ =====")
            print("1. Check Balance")
            print("2. Withdraw")
            print("3. Deposit")
            print("4. Statement")
            print("5. Exit")

            choice = int(input("Enter your choice: "))

            if choice == 1:
                check_balance()
            elif choice == 2:
                withdraw()
            elif choice == 3:
                deposit()
            elif choice == 4:
                show_statement()
            elif choice == 5:
                print("Thank you for using PNB ATM")
                break
            else:
                print("Invalid choice")
    else:
        print("Wrong PIN")



atm()