
# Case Study 01: Attendance Recovery Computation

# Getting input from the user
total_classes = int(input("Enter the total number of classes conducted: "))
attended_classes = int(input("Enter the number of classes attended: "))
required_attendance = float(input("Enter the required attendance percentage: "))

# Validating the input values
if total_classes <= 0:
    print("Invalid input! Total classes must be greater than zero.")

elif attended_classes < 0 or attended_classes > total_classes:
    print("Invalid input! Attended classes must be between 0 and total classes.")

elif required_attendance <= 0 or required_attendance >= 100:
    print("Invalid input! Required attendance must be between 0 and 100.")

else:
    # Calculating current attendance
    current_attendance = (attended_classes / total_classes) * 100

    print("\n----- ATTENDANCE REPORT -----")
    print("Total classes conducted:", total_classes)
    print("Classes attended:", attended_classes)
    print("Current attendance:", round(current_attendance, 2), "%")
    print("Required attendance:", required_attendance, "%")

    # Checking attendance eligibility
    if current_attendance >= required_attendance:
        print("You have already reached the required attendance.")

    else:
        # Calculating additional classes required
        additional_classes = 0

        while ((attended_classes + additional_classes) /
               (total_classes + additional_classes)) * 100 < required_attendance:

            additional_classes = additional_classes + 1

        print("Additional consecutive classes required:",
              additional_classes)

        print("Attendance after attending these classes:",
              round(((attended_classes + additional_classes) /
                     (total_classes + additional_classes)) * 100, 2), "%")
