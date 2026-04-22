import database
def deposit():
    amount = int(input("Enter amount to deposit: "))
    database.balance += amount
    database.bank_statement.append(f"Deposit: {amount} | Balance: {database.balance}")