total_discount = 0

response = input("Do you want to run this program? (Yes/No): ")

while response.lower() == "yes":
    quantity = int(input("Enter the quantity: "))
    price = float(input("Enter the price of the item: "))

    extended_price = quantity * price

    if extended_price > 10000:
        discount_percent = 0.25
    else:
        discount_percent = 0.10

    discount = extended_price * discount_percent
    total = extended_price - discount
    total_discount = total_discount + discount

    print(f"Extended price: ${extended_price:.2f}")
    print(f"Discount amount: ${discount:.2f}")
    print(f"Total: ${total:.2f}")

    response = input("Do you want to enter another order? (Yes/No): ")

print(f"Sum of all discounts: ${total_discount:.2f}")
