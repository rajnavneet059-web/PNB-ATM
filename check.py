import database
def check_balance():
    print("Your balance is:", database.balance)
    database.bank_statement.append(f"Checked Balance: {database.balance}")