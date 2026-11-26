# Case Study 02: ATM Transaction Sequence Simulation

## 1. Problem Statement

Develop a Python program to simulate ATM transactions. The program should process deposits and withdrawals, maintain the account balance, enforce withdrawal limits, reject invalid transactions, and generate a transaction summary.

## 2. Objectives

- To understand variables and data types in Python.
- To perform deposit and withdrawal operations.
- To use conditional statements for transaction validation.
- To use loops to process multiple transactions.
- To use lists to store transaction history.
- To calculate total deposits, total withdrawals, and final balance.

## 3. Assumptions

1. The user enters a valid numeric initial balance.
2. The initial balance must not be negative.
3. The withdrawal limit must be greater than zero.
4. The number of transactions must be greater than zero.
5. Transaction choices are:
   - 1 – Deposit
   - 2 – Withdrawal
6. Transaction amounts must be greater than zero.
7. A withdrawal cannot exceed the available balance or the withdrawal limit.
8. Transactions are processed in the order entered by the user.

## 4. Algorithm

1. Start the program.
2. Read the initial account balance.
3. Read the maximum withdrawal limit.
4. Read the number of transactions.
5. Initialize transaction totals and counters to zero.
6. Create an empty list to store transaction history.
7. Validate the initial account details.
8. If the details are invalid, display an error message.
9. Otherwise, repeat the transaction process for the specified number of transactions.
10. Display deposit and withdrawal options.
11. Read the transaction choice and amount.
12. Validate the transaction amount.
13. If the choice is deposit, add the amount to the balance.
14. If the choice is withdrawal, check the balance and withdrawal limit.
15. Update the balance and transaction totals if successful.
16. Store the transaction details in the list.
17. Display the current balance.
18. After all transactions, display the transaction history and summary.
19. Stop the program.

## 5. Flowchart

```text
             START
               |
               v
      Read account details
               |
               v
       Are details valid?
          /          \
        No            Yes
        |              |
        v              v
   Display error   Repeat transactions
        |              |
        |              v
        |       Read choice and amount
        |              |
        |              v
        |        Is amount valid?
        |          /       \
        |        No         Yes
        |        |           |
        |        v           v
        |      Reject    Check choice
        |                  |
        |          Deposit or Withdrawal
        |                  |
        |          Update or reject
        |                  |
        |          Store transaction
        |                  |
        |          More transactions?
        |                  |
        |                  v
        |          Display summary
        |                  |
        +------------------+
                           |
                           v
                          STOP
```

## 6. Pseudocode

```text
START

INPUT balance
INPUT withdrawal_limit
INPUT number_of_transactions

SET total_deposits = 0
SET total_withdrawals = 0
SET successful_transactions = 0
SET rejected_transactions = 0

CREATE empty list transactions

IF balance < 0 OR withdrawal_limit <= 0
   OR number_of_transactions <= 0 THEN

    DISPLAY "Invalid account details"

ELSE

    FOR each transaction:

        DISPLAY deposit and withdrawal options
        INPUT choice
        INPUT amount

        IF amount <= 0 THEN
            DISPLAY "Invalid amount"
            INCREASE rejected_transactions

        ELSE IF choice = 1 THEN
            ADD amount to balance
            ADD amount to total_deposits
            INCREASE successful_transactions
            STORE deposit details

        ELSE IF choice = 2 THEN

            IF amount > balance THEN
                DISPLAY "Insufficient balance"
                INCREASE rejected_transactions

            ELSE IF amount > withdrawal_limit THEN
                DISPLAY "Withdrawal limit exceeded"
                INCREASE rejected_transactions

            ELSE
                SUBTRACT amount from balance
                ADD amount to total_withdrawals
                INCREASE successful_transactions
                STORE withdrawal details
            END IF

        ELSE
            DISPLAY "Invalid transaction choice"
            INCREASE rejected_transactions
        END IF

        DISPLAY current balance

    END FOR

    DISPLAY transaction history
    DISPLAY total deposits
    DISPLAY total withdrawals
    DISPLAY successful transactions
    DISPLAY rejected transactions
    DISPLAY final balance

END IF

STOP
```

## 7. Python Source Code

The complete Python source code is available in the `program.py` file in this folder.

The program uses:
- Variables and data types
- Arithmetic operators
- Conditional statements (`if`, `elif`, `else`)
- `for` loop
- Lists
- List traversal
- Input and output statements

## 8. Test Cases

| Test Case | Initial Balance | Withdrawal Limit | Transaction | Expected Result |
|---|---:|---:|---|---|
| 1 | ₹5000 | ₹3000 | Deposit ₹2000, withdraw ₹1500, withdraw ₹1000 | Final balance ₹4500 |
| 2 | ₹1000 | ₹2000 | Withdraw ₹1500 | Insufficient balance |
| 3 | ₹5000 | ₹1000 | Withdraw ₹1500 | Withdrawal limit exceeded |
| 4 | ₹5000 | ₹2000 | Deposit -₹500 | Invalid amount |

### Expected Results

- Test Case 1: 3 successful transactions, 0 rejected transactions, final balance ₹4500.
- Test Case 2: Withdrawal rejected due to insufficient balance.
- Test Case 3: Withdrawal rejected because the withdrawal limit is exceeded.
- Test Case 4: Transaction rejected because the amount is invalid.

## 9. Output Screenshots

The actual output screenshots are saved in the `Screenshots` folder.

Suggested screenshots:

1. Successful deposit and withdrawal.
2. Insufficient balance message.
3. Withdrawal limit exceeded message.
4. Invalid transaction amount message.
5. Final ATM transaction summary.

## 10. Conclusion

The ATM Transaction Sequence Simulation was developed using Python. The program demonstrates deposit and withdrawal operations, balance management, transaction validation, loops, conditional statements, and lists. It generates a transaction summary containing the transaction history, total deposits, total withdrawals, successful transactions, rejected transactions, and final account balance.