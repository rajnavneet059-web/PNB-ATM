import database
def withdraw():
    amount = float(input("Enter amount to withdraw: "))
    if amount <= database.balance:
        database.balance -= amount
        print("Please collect your cash")
        database.bank_statement.append(f"Withdraw: {amount} | Balance: {database.balance}")
    else:
        print("Insufficient balance")