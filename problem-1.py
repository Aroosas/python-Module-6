import random

# Function that returns a random dice roll between 1 and 6
def roll_dice():
    return random.randint(1, 6)

# Main program
while True:
    result = roll_dice()
    print("Rolled:", result)
    if result == 6:
        break
