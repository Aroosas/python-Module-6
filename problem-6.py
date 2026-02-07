import math

# Function to calculate the unit price of a pizza per square meter
def pizza_unit_price(diameter_cm, price_eur):
    radius_m = (diameter_cm / 2) / 100  # convert radius to meters
    area_m2 = math.pi * radius_m ** 2
    unit_price = price_eur / area_m2
    return unit_price

# Main program
print("Enter details for the first pizza:")
diameter1 = float(input("Diameter (cm): "))
price1 = float(input("Price (€): "))

print("\nEnter details for the second pizza:")
diameter2 = float(input("Diameter (cm): "))
price2 = float(input("Price (€): "))

# Calculate unit prices
unit_price1 = pizza_unit_price(diameter1, price1)
unit_price2 = pizza_unit_price(diameter2, price2)

print(f"\nUnit price of pizza 1: {unit_price1:.2f} €/m²")
print(f"Unit price of pizza 2: {unit_price2:.2f} €/m²")

# Compare unit prices
if unit_price1 < unit_price2:
    print("Pizza 1 provides better value for money.")
elif unit_price2 < unit_price1:
    print("Pizza 2 provides better value for money.")
else:
    print("Both pizzas have the same value for money.")
