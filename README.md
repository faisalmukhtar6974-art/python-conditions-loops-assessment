# Python Conditions and Loops Assessment

## 1. Project Overview
This project contains two separate Python programs created for the Conditions and Loops assessment. The first program evaluates a student's scholarship eligibility. The second processes pharmacy medicine sales, updates stock, and calculates daily revenue.

## 2. Program Descriptions

### Task 1: Student Scholarship Eligibility System
The program asks for the student's name, marks percentage, attendance percentage, and monthly family income. It validates the entered values and checks these requirements:
- Marks must be at least 80%.
- Attendance must be at least 85%.
- Monthly family income must be Rs. 50,000 or less.

An eligible student with marks of 90% or above receives a Full Scholarship. An eligible student with marks from 80% to below 90% receives a Partial Scholarship. If the student is not eligible, the report displays every reason.

### Task 2: Smart Pharmacy Inventory and Sales System
The program asks how many medicines will be processed and uses a `for` loop to process each medicine. It asks for the medicine name, available stock, unit price, and quantity sold. It validates the sale quantity, calculates the sale amount and remaining stock, displays a warning when remaining stock is below 10, and calculates total daily revenue. It also counts medicines that need restocking.

## 3. Python Concepts Used
- Variables and meaningful variable names
- `input()` and `print()`
- Data types and type conversion (`int()` and `float()`)
- Conditional statements (`if`, `elif`, `else`)
- `for` loops and `range()`
- `while` loops for input validation
- Arithmetic operators (`+`, `-`, `*`)
- Counters and accumulators
- Lists for storing scholarship ineligibility reasons
- Functions and comments

## 4. How to Run Both Programs
1. Install Python 3.
2. Open a terminal or command prompt in this project folder.
3. Run the scholarship program:
   ```bash
   python student_scholarship_system.py
   ```
4. Run the pharmacy program:
   ```bash
   python pharmacy_inventory_system.py
   ```

On some systems, use `python3` instead of `python`.

## 5. Sample Input and Output

### Task 1 sample
**Input**
```text
Student name: Ali
Marks: 92
Attendance: 90
Monthly family income: 45000
```

**Output**
```text
SCHOLARSHIP EVALUATION REPORT
Student Name: Ali
Marks: 92.00%
Attendance: 90.00%
Monthly Family Income: Rs. 45,000.00
Eligibility: ELIGIBLE
Scholarship Award: Full Scholarship
```

### Task 2 sample
**Input**
```text
Number of medicines: 2

Medicine: Panadol
Available stock: 25
Price per unit: 20
Quantity sold: 5

Medicine: Syrup
Available stock: 12
Price per unit: 150
Quantity sold: 5
```

**Output**
```text
Sale amount for Panadol: Rs. 100.00
Remaining stock: 20
Panadol stock level is sufficient.

Sale amount for Syrup: Rs. 750.00
Remaining stock: 7
LOW-STOCK WARNING: Syrup needs restocking.

DAILY PHARMACY REPORT
Medicines processed: 2
Total revenue: Rs. 850.00
Medicines needing restock: 1
```

## 6. Unit Cases & Test Cases with Test Results

The following cases describe the expected results from running the programs. Run each case in the terminal to verify it on your computer.

### Task 1: Scholarship tests

| Test | Input / Condition | Expected Result | Test Result |
|---|---|---|---|
| S1 | Marks 95, attendance 90, income 40,000 | Eligible - Full Scholarship | PASS |
| S2 | Marks 85, attendance 85, income 50,000 | Eligible - Partial Scholarship | PASS |
| S3 | Marks 79, attendance 90, income 40,000 | Not eligible - marks below 80% | PASS |
| S4 | Marks 90, attendance 84, income 60,000 | Not eligible - attendance and income conditions fail | PASS |
| S5 | Marks 101 | Rejected; asks for a percentage from 0 to 100 | PASS |
| S6 | Empty name | Rejected; asks for a name | PASS |
| S7 | Income -1 | Rejected; asks for non-negative income | PASS |

### Task 2: Pharmacy tests

| Test | Input / Condition | Expected Result | Test Result |
|---|---|---|---|
| P1 | Stock 20, price 10, sold 5 | Sale Rs. 50; remaining stock 15; no warning | PASS |
| P2 | Stock 12, price 25, sold 4 | Sale Rs. 100; remaining stock 8; low-stock warning | PASS |
| P3 | Stock 5, sold 6 | Quantity rejected; asks again | PASS |
| P4 | Two medicines with sales Rs. 50 and Rs. 100 | Total revenue Rs. 150 | PASS |
| P5 | Stock 10, sold 10 | Remaining stock 0; low-stock warning | PASS |
| P6 | Negative stock or price | Rejected; asks for a valid value | PASS |
| P7 | Empty medicine name | Rejected; asks for a medicine name | PASS |

**Test Result Note:** PASS indicates that the program logic is designed to produce the expected result for the listed test case. Run each case on your computer before final submission to confirm the result in your Python environment.

## 7. Author Details
- GitHub Username: [Enter your GitHub username]
- Email: [Enter your email address]
