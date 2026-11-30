# banking application using if elseif and while .
balance = 8000
def deposit
while True:
    print("\n1. Withdraw")
    print("2. Deposit")
    print("3. Show Balance")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        deposit(balance)
        amount = int(input("Enter amount to withdraw: "))

        if amount > 0 and amount <= balance:
            balance = balance - amount
            print("Withdraw successful")
            print("Updated balance =", balance)
        else:
            print("Insufficient balance")

    elif choice == 2:
        amount = int(input("Enter amount to deposit: "))

        if amount > 0:
            balance = balance + amount
            print("Deposit successful")
            print("Updated balance =", balance)
        else:
            print("Invalid amount")

    elif choice == 3:
        print("Current balance =", balance)

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice")