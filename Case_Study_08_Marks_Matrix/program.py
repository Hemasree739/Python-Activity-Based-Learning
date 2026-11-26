
# Case Study 8: Student Marks Matrix Analysis

students = int(input("Enter number of students: "))
subjects = int(input("Enter number of subjects: "))

marks = []

# Input marks
for i in range(students):
    student_marks = []
    print(f"\nEnter marks for Student {i + 1}:")

    for j in range(subjects):
        mark = float(input(f"Enter marks for Subject {j + 1}: "))
        student_marks.append(mark)

    marks.append(student_marks)

# Display marks matrix
print("\nStudent Marks Matrix:")
for row in marks:
    print(row)

# Calculate total and average for each student
print("\nStudent-wise Analysis:")

for i in range(students):
    total = sum(marks[i])
    average = total / subjects

    print(f"Student {i + 1}:")
    print("Total Marks:", total)
    print("Average Marks:", average)

# Calculate subject-wise averages
print("\nSubject-wise Averages:")

for j in range(subjects):
    total = 0

    for i in range(students):
        total += marks[i][j]

    average = total / students
    print(f"Subject {j + 1} Average: {average}")

