
# IDR to KRW Exchange Calculator
# Version 2: Added input validation

try:
    # Get the amount in Indonesian Rupiah
    idr_amount = float(input("Enter amount in IDR: "))

    # Get the exchange rate
    exchange_rate = float(
        input("Enter exchange rate (1 IDR = ? KRW): ")
    )

    # Validate user input
    if idr_amount < 0:
        print("Error: IDR amount cannot be negative.")

    elif exchange_rate <= 0:
        print("Error: Exchange rate must be greater than zero.")

    else:
        # Calculate the amount in Korean Won
        krw_amount = idr_amount * exchange_rate

        # Display the result
        print("\n========== EXCHANGE RESULT ==========")
        print(f"IDR Amount: Rp{idr_amount:,.2f}")
        print(f"Exchange Rate: {exchange_rate}")
        print(f"KRW Amount: ₩{krw_amount:,.2f}")
        print("=====================================")

except ValueError:
    print("Error: Please enter a valid number.")
