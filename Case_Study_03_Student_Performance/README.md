# Case Study 03: Student Performance Trend Analysis

## 1. Problem Statement

Develop a Python program to analyze a student's marks in multiple tests. The program should calculate the average marks, identify the highest and lowest marks, and analyze the student's performance trend to determine whether it is improving, declining, or remaining consistent.

## 2. Objectives

- To understand variables and data types in Python.
- To store multiple test marks using lists.
- To use loops to collect and process marks.
- To calculate total and average marks.
- To identify the highest and lowest marks.
- To compare marks using conditional statements.
- To analyze the student's overall performance trend.

## 3. Assumptions

1. The student enters their name.
2. The number of tests must be greater than zero.
3. Marks must be between 0 and 100.
4. Marks are entered in the order in which the tests were conducted.
5. The program compares each test's marks with the previous test.
6. At least two tests are required to determine an overall performance trend.
7. The program assumes all tests have equal maximum marks.

## 4. Algorithm

1. Start the program.
2. Read the student's name.
3. Read the number of tests.
4. Create an empty list to store marks.
5. Check whether the number of tests is greater than zero.
6. If invalid, display an error message.
7. Otherwise, repeat the following steps for each test:
   - Read the marks.
   - Check whether the marks are between 0 and 100.
   - If invalid, display an error message and stop collecting marks.
   - Otherwise, add the marks to the list.
8. Check whether all marks were entered successfully.
9. Calculate the total marks and average.
10. Find the highest and lowest marks.
11. Display the student performance report.
12. Compare consecutive test marks:
    - If the current mark is greater, display improved performance.
    - If the current mark is lower, display declined performance.
    - Otherwise, display that performance remained the same.
13. Compare the first and last test marks to identify the overall trend.
14. Display the final result.
15. Stop the program.

## 5. Flowchart

```text
              START
                |
                v
       Read student name
       and number of tests
                |
                v
       Is number of tests
           greater than 0?
          /           \
        No             Yes
        |                |
        v                v
   Display error    Create empty list
                         |
                         v
                  Read test marks
                         |
                         v
                  Are marks valid?
                    /       \
                  No         Yes
                  |           |
                  v           v
             Display error  Add marks
                  |         to list
                  |           |
                  |           v
                  |     All marks entered?
                  |           |
                  |           v
                  |    Calculate total,
                  |    average, highest,
                  |    and lowest marks
                  |           |
                  |           v
                  |    Display report
                  |           |
                  |           v
                  |    Compare test marks
                  |           |
                  |           v
                  |    Analyze overall trend
                  |           |
                  |           v
                  |      Display result
                  |           |
                  +-----------+
                              |
                              v
                             STOP
```

## 6. Pseudocode

```text
START

INPUT student_name
INPUT number_of_tests

CREATE empty
