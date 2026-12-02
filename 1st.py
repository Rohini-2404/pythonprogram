def calculate_purchase_cost(quantity, price):
    return quantity * price
total_expense = 0
for day in range(1, 5):
    quantity = float(input("Enter vegetable quantity for day " + str(day) + " (kg): "))
    price = float(input("Enter price per kg: "))

    if quantity < 0 or price < 0:
        print("Error: Quantity and price cannot be negative")
    else:
        expense = calculate_purchase_cost(quantity, price)
        total_expense = total_expense + expense

        print("\nDay:", day)
        print("Quantity:", quantity, "kg")
        print("Daily Expense: Rs.", expense)
print("\nTotal Expense for 4 Days: Rs.", total_expense)
