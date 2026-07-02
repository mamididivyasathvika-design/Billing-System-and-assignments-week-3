class Bank_account:

    def __init__(self,balance):
        self.balance = balance

    def deposit(self,amount):
        if amount > 0:
           self.balance += amount
           print("Successfully deposited Rs. " + str(amount))
        else:
            print("Invalid amount! Please enter a valid number.")

    def with_draw(self,amount):
        if amount > self.balance:
            print("Insufficient balance! Operation failed.")
        elif amount <= 0:
            print("Invalid amount! Please enter a valid number.")
        else:
           self.balance -= amount
           print("Successfully withdrew Rs. " + str(amount))  

    def display_balance(self):
         return self.balance

my_account = Bank_account(int(input("Enter a balance amount in your account: ")))  

while True: 
    print("1. Deposit")         
    print("2. Withdraw") 
    print("3. Display balance") 
    print("4. Exit")

    choice = int(input("Choose an option (1-4): "))   
    if choice == 1:
        amount = float(input("Enter amount to deposit: "))
        my_account.deposit(amount)
    elif choice == 2:
        amount = float(input("Enter amount to withdraw: "))
        my_account.with_draw(amount)
    elif choice == 3:
        print("Current balance: Rs. " + str(my_account.display_balance()))  
    elif choice == 4:
        print("Exiting. Thank you!")
    else: 
        print("Invalid choice! Please choose between 1 and 4.")                   
    
