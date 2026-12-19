import csv
import os
from datetime import datetime

# File names
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_FILE = os.path.join(BASE_DIR, "stock_prices.csv")
OUTPUT_FILE = os.path.join(BASE_DIR, "portfolio_summary.csv")


# 1. Load S&P 500 dataset
import csv
import os


def load_stock_data():
    stocks = {}

    file_path = DATASET_FILE

    print("\nChecking dataset location:")
    print(file_path)

    if not os.path.isfile(file_path):
        print("\nERROR: CSV file does not exist!")
        print("Place sp500_tickers.csv in the project folder.")
        return stocks

    try:
        with open(file_path, "r", encoding="utf-8-sig", newline="") as file:

            reader = csv.DictReader(file)

            print("Dataset columns:", reader.fieldnames)

            for row in reader:

                ticker = row["Symbol"].strip().upper()

                stocks[ticker] = {
                    "company": row["Security"],
                    "sector": row["GICS Sector"],
                    "industry": row["GICS Sub-Industry"]
                }

        print("\nTotal stock records loaded:", len(stocks))

    except Exception as e:
        print("ERROR:", e)

    return stocks


# 2. Get valid positive number
def get_positive_number(message):

    while True:

        try:
            value = float(input(message))

            if value <= 0:
                print("Enter a value greater than zero.")
                continue

            return value

        except ValueError:
            print("Invalid input! Enter a number.")


# 3. Save portfolio results
def save_to_csv(portfolio):

    fieldnames = [
        "Date",
        "Symbol",
        "Company",
        "Sector",
        "Buy_Price",
        "Quantity",
        "Current_Price",
        "Investment",
        "Market_Value",
        "Profit_Loss",
        "Gain_Loss_Percentage"
    ]

    file_exists = os.path.exists(OUTPUT_FILE)

    write_header = (
        not file_exists or os.path.getsize(OUTPUT_FILE) == 0
    )

    with open(OUTPUT_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        if write_header:
            writer.writeheader()

        for stock in portfolio:

            writer.writerow(stock)

    print("\nPortfolio saved successfully!")
    print("Output file:", OUTPUT_FILE)


# 4. Main portfolio tracker
def portfolio_tracker():

    stocks = load_stock_data()

    if not stocks:
        print("No stock records loaded. Check your dataset.")
        return

    portfolio = []

    print("\n====================================")
    print("      STOCK PORTFOLIO TRACKER")
    print("====================================")

    print("Available S&P 500 stocks:", len(stocks))

    while True:

        symbol = input(
            "\nEnter Stock Symbol (or DONE to finish): "
        ).strip().upper()

        if symbol == "DONE":
            break

        # Check symbol in dataset
        if symbol not in stocks:
            print("Stock symbol not found in S&P 500 dataset!")
            continue

        company = stocks[symbol]

        print("\nCompany:", company["company"])
        print("Sector:", company["sector"])
        print("Industry:", company["industry"])

        # Get investment details
        buy_price = get_positive_number(
            "Enter buying price per share: "
        )

        quantity = get_positive_number(
            "Enter number of shares: "
        )

        current_price = get_positive_number(
            "Enter current market price per share: "
        )

        # Calculations
        investment = buy_price * quantity

        market_value = current_price * quantity

        profit_loss = market_value - investment

        percentage = (profit_loss / investment) * 100

        # Store results
        stock_record = {
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Symbol": symbol,
            "Company": company["company"],
            "Sector": company["sector"],
            "Buy_Price": round(buy_price, 2),
            "Quantity": quantity,
            "Current_Price": round(current_price, 2),
            "Investment": round(investment, 2),
            "Market_Value": round(market_value, 2),
            "Profit_Loss": round(profit_loss, 2),
            "Gain_Loss_Percentage": round(percentage, 2)
        }

        portfolio.append(stock_record)

        print("\nStock added successfully!")

    if not portfolio:
        print("\nNo stocks added to portfolio.")
        return

    # Calculate portfolio totals
    total_investment = sum(
        stock["Investment"] for stock in portfolio
    )

    total_market_value = sum(
        stock["Market_Value"] for stock in portfolio
    )

    total_profit_loss = total_market_value - total_investment

    total_percentage = (
        total_profit_loss / total_investment
    ) * 100

    # Display summary
    print("\n====================================")
    print("        PORTFOLIO SUMMARY")
    print("====================================")

    for stock in portfolio:

        print("\nStock:", stock["Symbol"])
        print("Company:", stock["Company"])
        print("Investment:", stock["Investment"])
        print("Market Value:", stock["Market_Value"])
        print("Profit/Loss:", stock["Profit_Loss"])
        print("Gain/Loss:", stock["Gain_Loss_Percentage"], "%")

    print("\n------------------------------------")
    print("Total Investment:", round(total_investment, 2))
    print("Total Market Value:", round(total_market_value, 2))
    print("Total Profit/Loss:", round(total_profit_loss, 2))
    print("Overall Gain/Loss:", round(total_percentage, 2), "%")
    print("------------------------------------")

    # Save CSV
    save_to_csv(portfolio)


# 5. Program execution
if __name__ == "__main__":
    portfolio_tracker()