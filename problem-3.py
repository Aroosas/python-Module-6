# Function to convert gallons to liters
def gallons_to_liters(gallons):
    return gallons * 3.78541  # 1 gallon ≈ 3.78541 liters


# Main program
while True:
    gallons = float(input("Enter volume in gallons (negative to quit): "))

    if gallons < 0:
        print("Program ended.")
        break

    liters = gallons_to_liters(gallons)
    print(f"{gallons} gallons = {liters:.2f} liters")
