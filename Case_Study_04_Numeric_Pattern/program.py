
# Case Study 04: Advanced Numeric Pattern Generator

# Getting the number of rows
rows = int(input("Enter the number of rows: "))

# Validating the input
if rows <= 0:
    print("Invalid input! Number of rows must be greater than zero.")

else:

    # Pattern 1: Increasing number triangle
    print("\nPattern 1: Increasing Number Triangle")

    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

    # Pattern 2: Repeated number triangle
    print("\nPattern 2: Repeated Number Triangle")

    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(i, end=" ")
        print()

    # Pattern 3: Inverted number triangle
    print("\nPattern 3: Inverted Number Triangle")

    for i in range(rows, 0, -1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

    # Pattern 4: Continuous number triangle
    print("\nPattern 4: Continuous Number Triangle")

    number = 1

    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(number, end=" ")
            number = number + 1
        print()

    print("\nAll patterns generated successfully.")
