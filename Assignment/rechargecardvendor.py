def recharge_card():
    total_sales = 0
    total_commission = 0

    number_of_sales = int(input("How many sales did you make today? "))

    for sale in range(number_of_sales):

        print("\nSale", sale + 1)
        
        network = input("Enter network (MTN, Glo, Airtel): ").strip().lower()
        amount = float(input("Enter airtime amount: "))

        if amount <= 0:
            print("Invalid amount")
            continue

        if network == "mtn":
            commission = amount * 0.02
        elif network == "glo":
            commission = amount * 0.015
        else:
            commission = amount * 0.01

        total_sales += amount
        total_commission += commission

    print("Total sales:", total_sales)
    print("Total commission earned:", total_commission)

recharge_card()