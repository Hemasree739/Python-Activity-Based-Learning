# Case Study 06 – Password Policy Validation Engine

## 1. Problem Statement

The objective of this case study is to develop a Python program that validates a password based on predefined security requirements. The program checks whether the entered password satisfies all the specified conditions and displays whether the password is valid or invalid.

## 2. Objectives

- To understand Python strings and string methods.
- To learn character validation.
- To implement conditional statements.
- To use loops for checking individual characters.
- To understand logical operators.
- To develop basic password validation skills.

## 3. Password Requirements

The password must contain:

1. At least 8 characters.
2. At least one uppercase letter.
3. At least one lowercase letter.
4. At least one digit.
5. At least one special character.

## 4. Algorithm

1. Start the program.
2. Get the password from the user.
3. Initialize four Boolean variables as False.
4. Define the special characters.
5. Traverse each character in the password using a for loop.
6. Check whether the character is uppercase.
7. Check whether the character is lowercase.
8. Check whether the character is a digit.
9. Check whether the character is a special character.
10. Verify all password conditions.
11. Display whether the password is valid or invalid.
12. Stop the program.

## 5. Flowchart

Start  
↓  
Enter Password  
↓  
Initialize Validation Variables  
↓  
Check Each Character  
↓  
Check Password Requirements  
↓  
Are All Conditions Satisfied?  
↓  
Yes → Display "Password is valid"  
No → Display "Password is invalid"  
↓  
Stop

## 6. Pseudocode

BEGIN

    INPUT password

    SET has_upper = FALSE
    SET has_lower = FALSE
    SET has_digit = FALSE
    SET has_special = FALSE

    FOR each character in password

        IF character is uppercase
            SET has_upper = TRUE

        ELSE IF character is lowercase
            SET has_lower = TRUE

        ELSE IF character is a digit
            SET has_digit = TRUE

        ELSE IF character is a special character
            SET has_special = TRUE

        END IF

    END FOR

    IF password length >= 8 AND all conditions are TRUE
        DISPLAY "Password is valid"
    ELSE
        DISPLAY "Password is invalid"
    END IF

END

## 7. Python Source Code

The Python implementation is available in the `program.py` file.

## 8. Test Cases

| Test Case | Input | Expected Output |
|---|---|---|
| 1 | Hello@123 | Password is valid |
| 2 | hello123 | Password is invalid |
| 3 | HELLO@123 | Password is invalid |
| 4 | HelloWorld@ | Password is invalid |
| 5 | Hi@12 | Password is invalid |

## 9. Output Screenshots

Attach screenshots of the Python program execution showing the successful and unsuccessful password validation results.

## 10. Conclusion

This case study helped in understanding password validation using Python. It improved knowledge of strings, string methods, loops, conditional statements, and Boolean variables. It also demonstrated how multiple conditions can be combined to validate user input.