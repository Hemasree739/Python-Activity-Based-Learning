# Case Study 10: Food Waste Monitoring System

## 1. Problem Statement

Develop a Python program to monitor food waste over several days. The program compares the number of meals prepared, meals served, and leftover meals. It calculates the food wastage percentage and identifies days when food waste exceeds the acceptable limit.

## 2. Objectives

- To understand the use of Python variables and loops.
- To accept daily food preparation and serving details.
- To calculate leftover meals.
- To calculate the food wastage percentage.
- To identify days with excessive food waste.
- To generate an overall food waste report.

## 3. Assumptions

- The number of days must be entered by the user.
- Meals prepared and served must be non-negative integers.
- Meals served cannot exceed meals prepared.
- The acceptable wastage percentage is provided by the user.
- Invalid daily entries are skipped.
- Food wastage is calculated using the total meals prepared.

## 4. Algorithm

1. Start the program.
2. Read the number of days.
3. Read the acceptable food wastage percentage.
4. Initialize total prepared, served, and wasted meals to zero.
5. Repeat the following steps for each day:
   - Read meals prepared.
   - Read meals served.
   - Validate the entered values.
   - Calculate leftover meals.
   - Calculate the wastage percentage.
   - Compare wastage with the acceptable limit.
   - Display a warning if the limit is exceeded.
   - Update the total meal counts.
6. Calculate overall food wastage percentage.
7. Display the final food waste report.
8. Stop the program.

## 5. Flowchart

Start → Read Number of Days → Read Acceptable Waste Limit → Enter Daily Meal Details → Validate Inputs → Calculate Leftover Meals → Calculate Wastage Percentage → Check Waste Limit → Update Totals → Display Final Report → Stop.

## 6. Pseudocode

```text
START

INPUT number_of_days
INPUT waste_limit

INITIALIZE total_prepared = 0
INITIALIZE total_served = 0
INITIALIZE total_wasted = 0

FOR each day:

    INPUT prepared
    INPUT served

    IF prepared < 0