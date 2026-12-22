
# Refactored Code

TAX_RATE = 0.17

def calculate_price_with_tax(unit_price, quantity):
    subtotal = unit_price * quantity
    total = subtotal + subtotal * TAX_RATE
    return total

# Test cases
assert calculate_price_with_tax(100, 2) == 234.0
assert calculate_price_with_tax(0, 5) == 0.0
assert calculate_price_with_tax(50, 1) == 58.5

print("Refactored code tests passed")
print("Total price:", calculate_price_with_tax(100, 2))
