
import json
import urllib.error
import urllib.request

# IDR to KRW Exchange Calculator
# Automatically retrieves the latest exchange rate

try:
    # Ask the user for the IDR amount
    idr_amount = float(input("Enter amount in IDR: "))

    if idr_amount < 0:
        print("Error: Amount cannot be negative.")

    else:
        # Retrieve the latest exchange rate from the API
        url = "https://api.frankfurter.dev/v2/rate/idr/krw"

        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.load(response)

        # Extract the exchange rate and date
        exchange_rate = data["rate"]
        rate_date = data["date"]

        # Calculate the converted amount
        krw_amount = idr_amount * exchange_rate

        # Display the result
        print("\n========== EXCHANGE RESULT ==========")
        print(f"IDR Amount: Rp{idr_amount:,.2f}")
        print(f"Exchange Rate: 1 IDR = {exchange_rate} KRW")
        print(f"Rate Date: {rate_date}")
        print(f"KRW Amount: ₩{krw_amount:,.2f}")
        print("=====================================")

except ValueError:
    print("Error: Please enter a valid number.")

except (urllib.error.URLError, TimeoutError):
    print("Error: Unable to retrieve exchange rate.")
    print("Please check your internet connection.")

except (KeyError, TypeError):
    print("Error: Unexpected exchange rate data received.")
