# Case Study 09: Tuple-Based Product Catalogue Audit

## 1. Problem Statement

Develop a Python program to manage and audit a product catalogue using tuples. Each product record contains a product ID, product name, price, and available stock quantity.

The program should identify invalid product records, calculate the total inventory value, and identify products that need replenishment based on their stock levels.

## 2. Objectives

- To understand and implement tuples in Python.
- To store product details using tuple data structures.
- To identify invalid product records.
- To calculate the total inventory value.
- To identify products requiring stock replenishment.
- To improve logical thinking and problem-solving skills.

## 3. Assumptions

- Each product has a unique product ID.
- Product price must be greater than zero.
- Stock quantity cannot be negative.
- Products with stock below the minimum stock level require replenishment.
- Product details are stored using tuples.
- Sample product records are provided within the program.

## 4. Algorithm

1. Start the program.
2. Create a collection of product records using tuples.
3. Initialize the inventory value to zero.
4. Read each product record.
5. Check whether the product ID, price, and stock quantity are valid.
6. Display invalid records separately.
7. Calculate the inventory value by multiplying price by stock quantity.
8. Add each valid product's inventory value to the total.
9. Check whether the stock quantity is below the minimum stock level.
10. Display products requiring replenishment.
11. Display the total inventory value.
12. Stop the program.

## 5. Flowchart

Start → Create Product Tuples → Validate Product Records → Calculate Inventory Value → Check Stock Levels → Display Audit Report → Stop.

## 6. Pseudocode

```text
START

Create product records using tuples

Set total_inventory_value = 0

FOR each product in product records:

    Extract product ID, name, price, stock

    IF product record is invalid:
        Display invalid product
    ELSE:
        Calculate inventory value
        Add value to total inventory value

        IF stock is below minimum stock:
            Display replenishment required

Display total inventory value

STOP
```

## 7. Concepts Used

- Python Tuples
- Variables
- Conditional Statements
- For Loop
- Arithmetic Operators
- Tuple Unpacking
- Data Validation

## 8. Test Cases

| Test Case | Input Condition | Expected Result |
|---|---|---|
| 1 | Valid product details | Product accepted |
| 2 | Negative price | Invalid product |
| 3 | Negative stock | Invalid product |
| 4 | Stock below minimum level | Replenishment required |
| 5 | Valid products with stock | Inventory value calculated |

## 9. Output Screenshots

Add your actual Python program output screenshots below.

- Screenshot 1: Product catalogue details.
- Screenshot 2: Invalid product records.
- Screenshot 3: Inventory value calculation.
- Screenshot 4: Products requiring replenishment.

## 10. Conclusion

This case study demonstrates how Python tuples can be used to store and manage product catalogue information. It helps in understanding tuple operations, data validation, inventory value calculation, and stock replenishment analysis. The program provides a simple approach to auditing product inventory efficiently.

---

**Project Name:** Tuple-Based Product Catalogue Audit

**Case Study Number:** 09

**Programming Language:** Python

**IDE Used:** Visual Studio Code
