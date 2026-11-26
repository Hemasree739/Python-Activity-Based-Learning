# Case Study 05 – Repeated Transaction Detection

## 1. Problem Statement
The objective of this case study is to develop a Python program to identify repeated transactions from a given list of transaction records. The program checks transaction details and detects duplicate entries to avoid counting the same transaction multiple times.

## 2. Objectives
- To understand Python lists and data handling.
- To identify duplicate transaction records.
- To apply conditional statements and loops.
- To improve problem-solving skills using Python.
- To display repeated transactions clearly.

## 3. Assumptions
- Transaction records are provided as input.
- Duplicate transactions contain identical transaction details.
- The program compares transaction records to identify repetitions.
- The input is handled according to the program's requirements.

## 4. Algorithm
1. Start the program.
2. Get the transaction records from the user.
3. Store the records in a list.
4. Create an empty list to store detected repeated transactions.
5. Traverse through the transaction records.
6. Check whether each transaction has already appeared.
7. If it has appeared, identify it as a repeated transaction.
8. Otherwise, consider it a new transaction.
9. Display the repeated transactions.
10. Stop the program.

## 5. Flowchart

Start  
↓  
Enter transaction records  
↓  
Store records in a list  
↓  
Check each transaction  
↓  
Is the transaction repeated?  
↓  
Yes → Display repeated transaction  
No → Continue checking  
↓  
Display results  
↓  
Stop

## 6. Pseudocode

BEGIN  
    INPUT transaction records  
    CREATE empty list for repeated transactions  

    FOR each transaction in records  
        IF transaction is already present  
            ADD transaction to repeated transactions  
        END IF  
    END FOR  

    DISPLAY repeated transactions  
END

## 7. Python Source Code

Refer to the `program.py` file in this folder.

## 8. Test Cases

| Test Case | Input | Expected Result |
|---|---|---|
| 1 | A101, A102, A101 | A101 is repeated |
| 2 | B101, B102, B103 | No repeated transactions |
| 3 | C101, C101, C101 | C101 is repeated |
| 4 | D101, D102, D103, D102 | D102 is repeated |

## 9. Output Screenshots

Insert the screenshots of the program execution here.

## 10. Conclusion

This case study helped in understanding how to identify duplicate transaction records using Python. It improved knowledge of lists, loops, conditional statements, and logical thinking. The program demonstrates how repeated transactions can be detected efficiently.
