def atm():
    balance = 50000

    while True:
        print("\n1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            amount = float(input("Enter deposit amount: "))

            if amount <= 0:
                print("Invalid amount")
            else:
                balance += amount
                print("Deposit successful")

        elif choice == "2":
            amount = float(input("Enter withdrawal amount: "))

            if amount < 0:
                print("Invalid amount")
            elif amount == 0:
                print("Invalid amount")
            elif amount > balance:
                print("Insufficient funds")
            else:
                balance -= amount
                print("Withdrawal successful")

        elif choice == "3":
            print("Your balance is:", balance)

        elif choice == "4":
            print("Thank you for using the banking app")
            break

        else:
            print("Invalid option")

atm()