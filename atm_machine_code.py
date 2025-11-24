def atm_simulator():
    # 1. Initialize variables (The "State" of the application)
    balance = 1000  # Starting money
    is_running = True

    print("---------------------------------")
    print("   Welcome to the Python ATM")
    print("---------------------------------")

    # 2. The Main Loop (Keeps the program running until user exits)
    while is_running:
        print(f"\nCurrent Balance: ${balance}")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Exit")
        
        choice = input("Choose an option (1-3): ")

        # 3. Handling Deposit
        if choice == '1':
            try:
                amount = float(input("Enter amount to deposit: "))
                if amount > 0:
                    balance += amount
                    print(f"Success! Added ${amount:.2f} to your account.")
                else:
                    print("Error: You cannot deposit a negative amount.")
            except ValueError:
                print("Invalid input! Please enter a number.")

        # 4. Handling Withdrawal (Logic Check)
        elif choice == '2':
            try:
                amount = float(input("Enter amount to withdraw: "))
                if amount > balance:
                    print("Insufficient funds! You can't withdraw more than you have.")
                elif amount <= 0:
                    print("Error: Amount must be positive.")
                else:
                    balance -= amount
                    print(f"Success! Withdrew ${amount:.2f}.")
            except ValueError:
                print("Invalid input! Please enter a number.")

        # 5. Exit
        elif choice == '3':
            print("Thank you for using Python ATM. Goodbye!")
            is_running = False # This breaks the loop

        # 6. Invalid Menu Choice
        else:
            print("That is not a valid option. Please try again.")

# Run the program
if __name__ == "__main__":
    atm_simulator()
    
