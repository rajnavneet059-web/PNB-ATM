import database
def show_statement():
    print("\n===== Transaction History =====")
    if len(database.bank_statement) == 0:
        print("No transactions yet")
    else:
        for record in database.bank_statement:
            print(record)