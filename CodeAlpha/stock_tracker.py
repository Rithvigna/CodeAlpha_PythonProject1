stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 300
}

stock_name = input("Enter Stock Name: ").upper()
quantity = int(input("Enter Quantity: "))

if stock_name in stocks:
    total_value = stocks[stock_name] * quantity

    print("Stock Price:", stocks[stock_name])
    print("Total Investment Value:", total_value)

    file = open("investment.txt", "w")
    file.write(f"Stock: {stock_name}\n")
    file.write(f"Quantity: {quantity}\n")
    file.write(f"Total Value: {total_value}\n")
    file.close()

    print("Data saved to investment.txt")

else:
    print("Stock not found!")