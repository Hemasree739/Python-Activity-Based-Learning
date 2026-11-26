
print("===== FOOD WASTE MONITORING SYSTEM =====")

days = int(input("Enter the number of days: "))

waste_limit = float(input("Enter acceptable waste percentage: "))

total_prepared = 0
total_served = 0
total_wasted = 0

for day in range(1, days + 1):

    print("\nDay", day)

    prepared = int(input("Enter meals prepared: "))
    served = int(input("Enter meals served: "))

    if prepared < 0 or served < 0:
        print("Invalid input! Meal counts cannot be negative.")
        continue

    if served > prepared:
        print("Invalid input! Meals served cannot exceed meals prepared.")
        continue

    leftover = prepared - served

    if prepared == 0:
        waste_percentage = 0
    else:
        waste_percentage = (leftover / prepared) * 100

    total_prepared += prepared
    total_served += served
    total_wasted += leftover

    print("Leftover meals:", leftover)
    print("Food wastage percentage:", round(waste_percentage, 2), "%")

    if waste_percentage > waste_limit:
        print("Warning: Food waste exceeds the acceptable limit!")
    else:
        print("Food waste is within the acceptable limit.")

print("\n===== FINAL FOOD WASTE REPORT =====")

print("Total meals prepared:", total_prepared)
print("Total meals served:", total_served)
print("Total leftover meals:", total_wasted)

if total_prepared > 0:
    overall_waste = (total_wasted / total_prepared) * 100
else:
    overall_waste = 0

print("Overall food wastage:", round(overall_waste, 2), "%")

print("\nThank you for using the Food Waste Monitoring System!")
