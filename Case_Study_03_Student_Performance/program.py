
# Case Study 03: Student Performance Trend Analysis

# Getting student details
student_name = input("Enter student name: ")
number_of_tests = int(input("Enter the number of tests: "))

# Creating a list to store marks
marks = []

# Validating the number of tests
if number_of_tests <= 0:
    print("Invalid number of tests!")

else:
    # Getting marks for each test
    for i in range(number_of_tests):
        mark = float(input("Enter marks for test " + str(i + 1) + ": "))

        if mark < 0 or mark > 100:
            print("Invalid marks! Marks must be between 0 and 100.")
            break

        marks.append(mark)

    # Checking whether all marks were entered
    if len(marks) == number_of_tests:

        # Calculating performance details
        total_marks = sum(marks)
        average = total_marks / number_of_tests
        highest_marks = max(marks)
        lowest_marks = min(marks)

        # Displaying student report
        print("\n===== STUDENT PERFORMANCE REPORT =====")
        print("Student Name:", student_name)
        print("Marks:", marks)
        print("Average Marks:", round(average, 2))
        print("Highest Marks:", highest_marks)
        print("Lowest Marks:", lowest_marks)

        # Analyzing performance trend
        print("\n===== PERFORMANCE TREND =====")

        for i in range(1, number_of_tests):
            if marks[i] > marks[i - 1]:
                print("Test", i + 1, ": Performance Improved")
            elif marks[i] < marks[i - 1]:
                print("Test", i + 1, ": Performance Declined")
            else:
                print("Test", i + 1, ": Performance Remained Same")

        # Overall performance comparison
        if number_of_tests > 1:
            if marks[-1] > marks[0]:
                print("\nOverall Result: Performance Improved")
            elif marks[-1] < marks[0]:
                print("\nOverall Result: Performance Declined")
            else:
                print("\nOverall Result: Performance Remained Same")

        print("\nAnalysis completed successfully.")

