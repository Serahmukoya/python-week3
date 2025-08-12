def calculate_discount(price, discount_percent):
    """Calculates final price after discount if discount >= 20%."""
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price, True
    else:
        return price, False


# Prompt the user for inputs
price = float(input("Enter the original price: "))
discount_percent = float(input("Enter the discount percentage: "))

final_price, discount_applied = calculate_discount(price, discount_percent)

if discount_applied:
    print(f"Final price after {discount_percent}% discount: {final_price:}")
else:
    print(f"No discount applied. Original price: {final_price:}")
