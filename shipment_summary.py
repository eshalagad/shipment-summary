import csv
import os


# Step 1: Read the orders from the CSV file
def read_orders():
    filename = "orders.csv" if os.path.exists("orders.csv") else "order.csv"

    orders = []

    with open(filename, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            orders.append(row)

    return orders


# Step 2: Calculate revenue, pending orders, and cancelled orders
def calculate_summary(orders):
    revenue_by_warehouse = {}
    pending_by_warehouse = {}
    cancelled_count = 0

    for order in orders:
        warehouse = order["warehouse"] if "warehouse" in order else order["Warehouse"]
        status = order["status"] if "status" in order else order["Status"]

        # Initialize warehouse counts and revenue
        if warehouse not in revenue_by_warehouse:
            revenue_by_warehouse[warehouse] = 0
            pending_by_warehouse[warehouse] = 0

        # Count shipped orders and calculate their revenue
        if status.strip().lower() == "shipped":
            if "quantity" in order and "unit_price" in order:
                quantity = float(order["quantity"])
                unit_price = float(order["unit_price"])
                revenue_by_warehouse[warehouse] += quantity * unit_price

            elif "Quantity x unit price (Rs)" in order:
                quantity, unit_price = order[
                    "Quantity x unit price (Rs)"
                ].split("x")
                revenue_by_warehouse[warehouse] += (
                    float(quantity.strip()) * float(unit_price.strip())
                )

        # Count pending orders for each warehouse
        elif status.strip().lower() == "pending":
            pending_by_warehouse[warehouse] += 1

        # Count cancelled orders without adding revenue
        elif status.strip().lower() == "cancelled":
            cancelled_count += 1

    return revenue_by_warehouse, pending_by_warehouse, cancelled_count


# Step 3: Find the warehouse with the most pending orders
def find_most_pending(pending_by_warehouse):
    if not pending_by_warehouse:
        return "None", 0

    warehouse = max(
        pending_by_warehouse,
        key=pending_by_warehouse.get
    )

    return warehouse, pending_by_warehouse[warehouse]


# Step 4: Create the summary lines in the required order
def create_summary(revenue_by_warehouse, pending_by_warehouse,
                   cancelled_count):

    lines = ["Shipped revenue by warehouse:"]

    total_revenue = sum(revenue_by_warehouse.values())

    for warehouse in sorted(revenue_by_warehouse):
        lines.append(
            f"{warehouse}: Rs {revenue_by_warehouse[warehouse]:.2f}"
        )

    most_pending, pending_count = find_most_pending(
        pending_by_warehouse
    )

    lines.append(f"Orders cancelled: {cancelled_count}")

    lines.append(
        f"Warehouse with most pending orders: "
        f"{most_pending} ({pending_count})"
    )

    lines.append(f"Total shipped revenue: Rs {total_revenue:.2f}")

    return lines


# Step 5: Print the summary on the screen
def print_summary(lines):
    for line in lines:
        print(line)


# Step 6: Save the same summary to summary.txt
def save_summary(lines):
    with open("summary.txt", "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")


# Step 7: Run the complete program
def main():
    orders = read_orders()

    revenue_by_warehouse, pending_by_warehouse, cancelled_count = (
        calculate_summary(orders)
    )

    summary_lines = create_summary(
        revenue_by_warehouse,
        pending_by_warehouse,
        cancelled_count
    )

    print_summary(summary_lines)

    save_summary(summary_lines)


if __name__ == "__main__":
    main()
