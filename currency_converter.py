rates = {"usd": 1.70, "eur": 1.85, "try": 0.05}

while True:
    currency = input("Enter currency (usd, eur, try) or 'exit': ")
    if currency == "exit":
        break
    amount = float(input("Enter amount in AZN: "))
    if currency in rates:
        converted_amount = amount / rates[currency]
        print("Converted amount:", round(converted_amount, 2), currency)
    else:
        print("Unsupported currency.")
