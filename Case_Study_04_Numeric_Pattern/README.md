# Case Study 04: Advanced Numeric Pattern Generator

## 1. Problem Statement

Develop a Python program to generate different numeric patterns based on the number of rows entered by the user. The program should generate increasing, repeated, inverted, and continuous number triangles using nested loops.

## 2. Objectives

- To understand the use of variables and data types.
- To learn the working of `for` loops.
- To understand nested loops.
- To generate different numeric patterns.
- To use the `range()` function.
- To understand the use of `print()` and `end`.
- To apply conditional statements for input validation.

## 3. Assumptions

1. The user enters the number of rows as an integer.
2. The number of rows must be greater than zero.
3. The program generates four different numeric patterns.
4. Each pattern is displayed separately.
5. The program uses nested `for` loops to generate the patterns.
6. Negative numbers and zero are considered invalid inputs.

## 4. Algorithm

1. Start the program.
2. Read the number of rows from the user.
3. Check whether the number of rows is greater than zero.
4. If the input is invalid, display an error message.
5. Otherwise, generate the following patterns:

   **Pattern 1: Increasing Number Triangle**
   - Use an outer loop to control rows.
   - Use an inner loop to print numbers from 1 to the current row number.

   **Pattern 2: Repeated Number Triangle**
   - Use an outer loop to control rows.
   - Use an inner loop to print the current row number repeatedly.

   **Pattern 3: Inverted Number Triangle**
   - Use an outer loop starting from the entered number of rows and decreasing to 1.
   - Use an inner loop to print numbers from 1 to the current row number.

   **Pattern 4: Continuous Number Triangle**
   - Initialize a variable `number` to 1.
   - Use nested loops to print continuous numbers.
   - Increase the number after every print.

6. Display a completion message.
7. Stop the program.

## 5. Flowchart

```text
              START
                |
                v
         Read
         