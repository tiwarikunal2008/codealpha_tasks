stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130,
    "MSFT": 320
}

def get_portfolio():
    portfolio = {}

    print("Available stocks:", ", ".join(stock_prices.keys()))
    print("Type 'done' when you are finished adding stocks.\n")

    while True:
        stock = input("Enter stock symbol: ").upper().strip()

        if stock == "DONE":
            break

        if stock not in stock_prices:
            print("Stock not found. Please choose from the available list.\n")
            continue

        try:
            quantity = int(input("Enter quantity: "))
        except ValueError:
            print("Please enter a valid number.\n")
            continue

        if quantity <= 0:
            print("Quantity must be greater than zero.\n")
            continue

        portfolio[stock] = portfolio.get(stock, 0) + quantity
        print(f"Added {quantity} shares of {stock}.\n")

    return portfolio

def calculate_summary(portfolio):
    total_value = 0
    summary_lines = []

    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        value = price * quantity
        total_value += value
        summary_lines.append(f"{stock}: {quantity} shares x ${price} = ${value}")

    return summary_lines, total_value

def save_to_file(summary_lines, total_value):
    choice = input("Do you want to save the summary to a file? (yes/no): ").lower().strip()

    if choice != "yes":
        return

    with open("portfolio_summary.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write("------------------------\n")
        for line in summary_lines:
            file.write(line + "\n")
        file.write("------------------------\n")
        file.write(f"Total Investment: ${total_value}\n")

    print("Summary saved to portfolio_summary.txt")

def main():
    print("Welcome to the Stock Portfolio Tracker\n")

    portfolio = get_portfolio()

    if not portfolio:
        print("No stocks were added. Exiting.")
        return

    summary_lines, total_value = calculate_summary(portfolio)

    print("\nPortfolio Summary")
    print("------------------------")
    for line in summary_lines:
        print(line)
    print("------------------------")
    print(f"Total Investment: ${total_value}")

    save_to_file(summary_lines, total_value)

if __name__ == "__main__":
    main()