
# Case Study 02: ATM Transaction Sequence Simulation

# Getting initial account details
balance = float(input("Enter the initial account balance: "))
withdrawal_limit = float(input("Enter the maximum withdrawal limit: "))
number_of_transactions = int(input("Enter the number of transactions: "))

# Initializing transaction details
total_deposits = 0
total_withdrawals = 0
successful_transactions = 0
rejected_transactions = 0

# Creating a list to store transaction details
transactions = []

# Validating initial inputs
if balance < 0 or withdrawal_limit <= 0 or number_of_transactions <= 0:
    print("Invalid account details or transaction count.")

else:
    # Processing transactions
    for i in range(number_of_transactions):

        print("\nTransaction", i + 1)
        print("1. Deposit")
        print("2. Withdrawal")

        choice = int(input("Enter your transaction choice: "))
        amount = float(input("Enter the transaction amount: "))

        if amount <= 0:
            print("Invalid amount. Transaction rejected.")
            transactions.append("Transaction rejected: Invalid amount")
            rejected_transactions += 1

        elif choice == 1:
            balance = balance + amount
            total_deposits += amount
            successful_transactions += 1

            transactions.append("Deposit: Rs. " + str(amount))
            print("Deposit successful.")

        elif choice == 2:

            if amount > balance:
                print("Insufficient balance. Transaction rejected.")
                transactions.append("Withdrawal rejected: Insufficient balance")
                rejected_transactions += 1

            elif amount > withdrawal_limit:
                print("Withdrawal limit exceeded. Transaction rejected.")
                transactions.append("Withdrawal rejected: Limit exceeded")
                rejected_transactions += 1

            else:
                balance = balance - amount
                total_withdrawals += amount
                successful_transactions += 1

                transactions.append("Withdrawal: Rs. " + str(amount))
                print("Withdrawal successful.")

        else:
            print("Invalid transaction choice.")
            transactions.append("Transaction rejected: Invalid choice")
            rejected_transactions += 1

        print("Current balance: Rs.", round(balance, 2))

    # Displaying transaction summary
    print("\n========== ATM TRANSACTION SUMMARY ==========")

    print("\nTransaction History:")

    for transaction in transactions:
        print(transaction)

    print("\nTotal Deposits: Rs.", round(total_deposits, 2))
    print("Total Withdrawals: Rs.", round(total_withdrawals, 2))
    print("Successful Transactions:", successful_transactions)
    print("Rejected Transactions:", rejected_transactions)
    print("Final Account Balance: Rs.", round(balance, 2))

    print("\nThank you for using the ATM!")

