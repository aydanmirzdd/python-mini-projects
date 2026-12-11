def calculate_electricity_bill(kwh):
    if kwh <= 200:
        bill = kwh * 0.08
    elif 200 < kwh <= 300:
        bill = (kwh - 200) * 0.10 + 200 * 0.08
    elif kwh > 300:
        bill = (kwh - 300) * 0.15 + 200 * 0.08 + 100 * 0.10
    return bill

while True:
    kwh = int(input("Enter monthly consumption in kWh (enter -1 to exit): "))
    if kwh == -1:
        print("Program exited.")
        break
    print("Total bill:", round(calculate_electricity_bill(kwh), 2), "AZN")
