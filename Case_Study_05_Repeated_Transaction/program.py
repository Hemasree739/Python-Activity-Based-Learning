
# Case Study 05: Repeated Transaction Detection

# Getting the number of transactions
number_of_transactions = int(input("Enter the number of transactions: "))

# Creating a list to store transactions
transactions = []

if number_of_transactions <= 0:
    print("Invalid input! Number of transactions must be greater than zero.")

else:
    # Getting transaction amounts
    for i in range(number_of_transactions):
        amount = float(input("Enter transaction amount " + str(i + 1) + ": "))

        if amount <= 0:
            print("Invalid amount! Transaction amount must be greater than zero.")
            break

        transactions.append(amount)

    # Checking whether all transactions are valid
    if len(transactions) == number_of_transactions:

        print("\n===== TRANSACTION DETAILS =====")
        print("Transaction amounts:", transactions)

        # Creating a list to store repeated amounts
        repeated_transactions = []

        # Finding repeated transactions
        for amount in transactions:

            if transactions.count(amount) > 1:
                if amount not in repeated_transactions:
                    repeated_transactions.append(amount)

        # Displaying repeated transactions
        print("\n===== REPEATED TRANSACTIONS =====")

        if len(repeated_transactions) == 0:
            print("No repeated transactions found.")

        else:
            for amount in repeated_transactions:
                print("Amount:", amount,
                      "| Occurrences:", transactions.count(amount))

        # Displaying transaction summary
        print("\n===== TRANSACTION SUMMARY =====")
        print("Total transactions:", len(transactions))
        print("Unique transaction amounts:", len(set(transactions)))
        print("Repeated transaction amounts:", len(repeated_transactions))
        print("Total transaction value:", sum(transactions))

        print("\nTransaction analysis completed successfully.")
