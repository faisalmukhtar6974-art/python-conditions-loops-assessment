# Smart Pharmacy Inventory and Sales System
# Processes medicine sales, updates stock, and calculates daily revenue.

def get_positive_count(prompt, allow_zero=False):
    """Read a whole-number count and validate it."""
    while True:
        try:
            value = int(input(prompt))
            minimum = 0 if allow_zero else 1
            if value >= minimum:
                return value
            print(f"Enter a whole number greater than or equal to {minimum}.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_price():
    """Read a non-negative medicine price."""
    while True:
        try:
            price = float(input("Enter price per unit (Rs.): "))
            if price >= 0:
                return price
            print("Price cannot be negative.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    medicine_count = get_positive_count("How many medicines do you want to process? ")

    total_revenue = 0.0  # Accumulator for all medicine sales.
    restock_count = 0    # Counter for medicines with fewer than 10 units left.

    for number in range(1, medicine_count + 1):
        print(f"\n--- Medicine {number} of {medicine_count} ---")

        while True:
            medicine_name = input("Enter medicine name: ").strip()
            if medicine_name:
                break
            print("Medicine name cannot be empty.")

        stock = get_positive_count("Enter available stock: ", allow_zero=True)
        price = get_price()

        # Do not allow a sale larger than the available stock.
        while True:
            quantity_sold = get_positive_count("Enter quantity sold: ", allow_zero=True)
            if quantity_sold <= stock:
                break
            print(f"Only {stock} unit(s) are available. Enter a valid quantity.")

        sale_amount = price * quantity_sold
        remaining_stock = stock - quantity_sold
        total_revenue += sale_amount

        print(f"Sale amount for {medicine_name}: Rs. {sale_amount:,.2f}")
        print(f"Remaining stock: {remaining_stock}")

        if remaining_stock < 10:
            print(f"LOW-STOCK WARNING: {medicine_name} needs restocking.")
            restock_count += 1
        else:
            print(f"{medicine_name} stock level is sufficient.")

    print("\n========== DAILY PHARMACY REPORT ==========")
    print(f"Medicines processed: {medicine_count}")
    print(f"Total revenue: Rs. {total_revenue:,.2f}")
    print(f"Medicines needing restock: {restock_count}")
    print("============================================")


if __name__ == "__main__":
    main()
