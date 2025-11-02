
stock_prices = {
    "BAJAJ": 180,
    "TATA": 250,
    "RELIANCE": 140,
    "SBI": 330,
    "BIRLA": 125
}

def calculate_investment(portfolio):
    total_value = 0
    for stock, quantity in portfolio.items():
        price = stock_prices.get(stock.upper(), 0)
        total_value += price * quantity
    return total_value

def main():
    print("Welcome to the Stock Portfolio Tracker!")
    print("Available stocks:", ", ".join(stock_prices.keys()))
    
    portfolio = {}
    
    while True:
        stock = input("Enter stock symbol (or 'done' to finish): ").upper()
        if stock == "DONE":
            break
        if stock not in stock_prices:
            print(" Stock not found in list! Please choose from available stocks.")
            continue
        try:
            quantity = int(input(f"Enter quantity for {stock}: "))
            portfolio[stock] = portfolio.get(stock, 0) + quantity
        except ValueError:
            print(" Please enter a valid number.")
    
    total = calculate_investment(portfolio)
    
    print("\n Your Portfolio Summary:")
    for stock, qty in portfolio.items():
        print(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${qty * stock_prices[stock]}")
    print(f"\n Total Investment Value: ${total}")

    # Optional: Save to file
    save = input("\nDo you want to save the result to a file? (yes/no): ").lower()
    if save == "yes":
        with open("portfolio_summary.txt", "w") as f:
            f.write("Stock Portfolio Summary\n")
            f.write("=======================\n")
            for stock, qty in portfolio.items():
                f.write(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${qty * stock_prices[stock]}\n")
            f.write(f"\nTotal Investment Value: ${total}\n")
        print(" Portfolio summary saved to 'portfolio_summary.txt'")


if __name__ == "__main__":
    main()
