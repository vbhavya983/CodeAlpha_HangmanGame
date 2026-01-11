# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320
}

total_investment = 0
portfolio = {}

print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock_name = input("Enter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available.")
        continue

    quantity = int(input(f"Enter quantity of {stock_name}: "))
    cost = stock_prices[stock_name] * quantity

    portfolio[stock_name] = cost
    total_investment += cost

print("\n--- Portfolio Summary ---")
for stock, value in portfolio.items():
    print(f"{stock}: ₹{value}")

print(f"Total Investment Value: ₹{total_investment}")

# Optional: Save to file
save = input("\nDo you want to save the result to a file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w", encoding="utf-8") as file:
        file.write("Stock Portfolio Summary\n")
        for stock, value in portfolio.items():
            file.write(f"{stock}: ₹{value}\n")
        file.write(f"Total Investment: ₹{total_investment}")
    print("Portfolio saved to portfolio.txt")
