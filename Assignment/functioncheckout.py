def run_checkout():
    subtotal = 0.0

    print("Enter item prices, type 'done' to finish.")

    while True:
        price_input = input("Enter price: ")

        if price_input.lower() == "done":
            break

        price = float(price_input)

        if price < 0:
            print("Negative prices are not allowed.")
            continue

        subtotal += price

    print(f"Subtotal: {subtotal}")

    while True:
        payment = float(input("Enter payment amount: "))

        if payment >= subtotal:
            break

        print("Insufficient payment. Try again.")

    change = payment - subtotal

    return change


print("Change due:", run_checkout())