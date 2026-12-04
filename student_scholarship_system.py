# Student Scholarship Eligibility System
# Checks scholarship eligibility using marks, attendance, and family income.

def get_percentage(prompt):
    """Read and validate a percentage between 0 and 100."""
    while True:
        try:
            value = float(input(prompt))
            if 0 <= value <= 100:
                return value
            print("Invalid input. Enter a value from 0 to 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def get_income():
    """Read and validate non-negative monthly family income."""
    while True:
        try:
            income = float(input("Enter monthly family income (Rs.): "))
            if income >= 0:
                return income
            print("Income cannot be negative.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    # Keep asking until the user enters a non-empty name.
    while True:
        name = input("Enter student name: ").strip()
        if name:
            break
        print("Name cannot be empty.")

    marks = get_percentage("Enter marks percentage: ")
    attendance = get_percentage("Enter attendance percentage: ")
    income = get_income()

    reasons = []
    if marks < 80:
        reasons.append("Marks are below 80%.")
    if attendance < 85:
        reasons.append("Attendance is below 85%.")
    if income > 50000:
        reasons.append("Monthly family income is above Rs. 50,000.")

    print("\n========== SCHOLARSHIP EVALUATION REPORT ==========")
    print(f"Student Name: {name}")
    print(f"Marks: {marks:.2f}%")
    print(f"Attendance: {attendance:.2f}%")
    print(f"Monthly Family Income: Rs. {income:,.2f}")

    if not reasons:
        print("Eligibility: ELIGIBLE")
        if marks >= 90:
            print("Scholarship Award: Full Scholarship")
        else:
            print("Scholarship Award: Partial Scholarship")
    else:
        print("Eligibility: NOT ELIGIBLE")
        print("Reason(s):")
        for reason in reasons:
            print(f"- {reason}")

    print("===================================================")


if __name__ == "__main__":
    main()
