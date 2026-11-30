
balance = 1000

def deposit():
    global balance
    amount = int(input("Enter deposit amount: "))
    balance = balance + amount
    print("Updated balance =", balance)

def withdraw():
    global balance
    amount = int(input("Enter withdrawal amount: "))
    if amount <= balance:
        balance = balance - amount
        print("Updated balance =", balance)
    else:
        print("Insufficient balance")

def show_balance():
    print("Your balance =", balance)


while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Show Balance")
    print("4. Exit")

    try:
        choice = (input("Enter your choice: "))
        if choice == 1:
            deposit()
        
        elif choice == 2:
            withdraw()
        
        elif choice == 3:
            show_balance()
        
        elif choice == 4:
            print("Thank you!")
            break
        else:
            print("Invalid choice")
    except ValueError:
        print("please enter only valid number")


        
       
