# Function to return the sum of all numbers in a list
def sum_list(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

# Main program
my_numbers = [5, 12, 7, 3, 10]  # Example list
result = sum_list(my_numbers)
print("The sum of the numbers is:", result)
