import numpy as np

months = np.array(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
)

sales = []

print("Enter the sales (in $1000) for each month")

for month in months:
    value = float(input(f"{month}: "))
    sales.append(value)

sales = np.array(sales)

print("\n--- Company Sales Analysis ---")

print(f"Total sales for the year: ${np.sum(sales) * 1000:.2f}")
print(f"Average monthly sales: ${np.mean(sales) * 1000:.2f}")

print(
    f"Month with highest sales: "
    f"{months[np.argmax(sales)]} (${np.max(sales) * 1000:.2f})"
)

print(
    f"Month with lowest sales: "
    f"{months[np.argmin(sales)]} (${np.min(sales) * 1000:.2f})"
)

above_average_months = months[sales > np.mean(sales)]
below_average_months = months[sales < np.mean(sales)]

print("Above average sales months:", above_average_months)
print("Below average sales months:", below_average_months)
