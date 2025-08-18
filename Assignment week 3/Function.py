# Prompt user for input first
original_price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the discount percentage: "))

# Define the function
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_rate = discount_percent / 100
        final_price = price - (price * discount_rate)
        return final_price
    else:
        return price

# Call the function with user inputs
final_price = calculate_discount(original_price, discount_percent)

# Print result
print("Final Price:", final_price)
