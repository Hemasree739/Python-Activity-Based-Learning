
# CASE STUDY 01: ATTENDANCE RECOVERY COMPUTATION

## 1. Problem Statement

Develop a Python program to calculate the current attendance percentage of a student and determine the minimum number of consecutive classes the student must attend to achieve the required attendance percentage.

The program should accept the total number of classes conducted, the number of classes attended, and the required attendance percentage. It should validate the inputs and calculate the additional classes required using conditional statements and loops.

## 2. Objectives

- To calculate the current attendance percentage.
- To check whether a student meets the required attendance percentage.
- To determine the minimum additional consecutive classes required.
- To validate the input values.
- To understand the use of variables, operators, conditional statements, and while loops in Python.

## 3. Assumptions

1. Total classes conducted must be greater than zero.
2. Attended classes cannot be negative.
3. Attended classes cannot exceed total classes conducted.
4. Required attendance percentage must be greater than 0 and less than 100.
5. The student attends every upcoming class without being absent.
6. Each additional class increases both the total classes and attended classes by one.

## 4. Algorithm

1. Start the program.
2. Read the total number of classes conducted.
3. Read the number of classes attended.
4. Read the required attendance percentage.
5. Validate the entered values.
6. If the values are invalid, display an error message.
7. Otherwise, calculate the current attendance percentage.
8. Display the attendance details.
9. Check whether the current attendance meets the required percentage.
10. If the requirement is already achieved, display an eligibility message.
11. Otherwise, initialize the additional classes count to zero.
12. Use a while loop to increase the additional classes count until the required attendance is achieved.
13. Display the minimum additional classes required.
14. Calculate and display the final attendance percentage.
15. Stop the program.

## 5. Flowchart

The flowchart represents the sequence of operations performed by the attendance recovery program.

Flow:

Start
  |
Input total classes, attended classes,
and required attendance
  |
Validate input values
  |
Are inputs valid?
  | No
Display error message
  |
 Stop

  | Yes
Calculate current attendance
  |
Is current attendance >= required attendance?
  | Yes
Display eligible message
  |
 Stop

  | No
Initialize additional_classes = 0
  |
Check attendance using while loop
  |
Increase additional_classes by 1
  |
Has required attendance been achieved?
  | No
Repeat loop
  |
  | Yes
Display additional classes required
  |
Display final attendance
  |
 Stop

## 6. Pseudocode

BEGIN

    INPUT total_classes
    INPUT attended_classes
    INPUT required_attendance

    IF total_classes <= 0 THEN
        DISPLAY "Invalid total classes"

    ELSE IF attended_classes < 0 OR attended_classes > total_classes THEN
        DISPLAY "Invalid attended classes"

    ELSE IF required_attendance <= 0 OR required_attendance >= 100 THEN
        DISPLAY "Invalid required attendance"

    ELSE

        current_attendance =
        (attended_classes / total_classes) * 100

        DISPLAY current_attendance

        IF current_attendance >= required_attendance THEN
            DISPLAY "Required attendance achieved"

        ELSE
            additional_classes = 0

            WHILE attendance < required_attendance
                additional_classes = additional_classes + 1
            END WHILE

            DISPLAY additional_classes
        END IF

    END IF

END

## 7. Python Source Code

The complete Python implementation is available in the file:

program.py

It uses:
- Variables and data types
- Input and output functions
- Arithmetic operators
- Conditional statements
- While loop
- Type conversion

## 8. Test Cases

| Test Case | Total Classes | Attended Classes | Required Attendance | Expected Result |
|-----------|---------------|------------------|---------------------|-----------------|
| 1 | 100 | 70 | 75% | 20 additional classes |
| 2 | 100 | 80 | 75% | Requirement already achieved |
| 3 | 50 | 30 | 75% | 30 additional classes |
| 4 | 100 | 60 | 80% | 100 additional classes |

## 9. Output Screenshots

The actual program execution screenshots are stored in the Screenshots folder.

## 10. Conclusion

The Attendance Recovery Computation program successfully calculates the current attendance percentage and determines the minimum number of additional consecutive classes required to reach the specified attendance threshold.

This case study helps in understanding Python variables, data types, arithmetic operators, conditional statements, input validation, and while loops through a practical real-world application.
