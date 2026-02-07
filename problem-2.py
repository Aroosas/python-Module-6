import random

# Function that returns a random dice roll between 1 and num_sides
def roll_dice(num_sides):
    return random.randint(1, num_sides)

# Main program
num_sides = int(input("Enter the number of sides on the dice: "))
max_number = num_sides

print(f"Rolling a {num_sides}-sided dice until we get {max_number}...")

while True:
    result = roll_dice(num_sides)
    print("Rolled:", result)
    if result == max_number:
        break
