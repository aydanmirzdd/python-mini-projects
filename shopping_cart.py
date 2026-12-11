def calculate_cart(prices):
    total = 0
    for price in prices:
        total = total + price
    if total > 100:
        final_total = total * 0.9
    else:
        final_total = total
    return total, final_total

n = int(input("Enter the number of items: "))
prices = []
for i in range(n):
    price = int(input("Enter item price: "))
    prices.append(price)

initial_total, payable_amount = calculate_cart(prices)
print("Initial total:", initial_total, "AZN")
print("Final payable amount:", payable_amount, "AZN")
