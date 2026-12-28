def show_balance(balance):
    print(f"Your current balance is: ${balance:.2f}")

def deposit():
    amount = float(input("Enter the amount to deposit: "))
    if amount < 0:
        print("Error: Deposit amount cannot be negative.")
        return 0
    return amount 

def withdraw(balance):
    amount = float(input("Enter the amount to withdraw: "))
    if balance <= 0:
        print("Insufficient Balance. You cannot withdraw any amount.") 
    return amount


def main():
    balance = 0
    is_running = True


    while is_running:
        print("------------------------------------")
        print ("Welcome to the Banking Program!")
        print("------------------------------------")
        print ("1. Show Balance")
        print ("2. Deposit")
        print ("3. Withdraw")
        print ("4. Exit")
        print("------------------------------------")

        choice = input("Please select an option from 1-4: ")

        if choice == "1":
            show_balance(balance)
        elif choice == "2": 
            balance += deposit()
        elif choice == "3":
            balance -= withdraw(balance)
        elif choice == "4":
            is_running = False
            print("Thank you for using our banking program. Goodbye!")
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()