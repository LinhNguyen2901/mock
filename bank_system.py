"""
Create a simple application that simulates a basic banking system. 
The system should allow users to perform the following actions with a single account: 
Check the current balance, deposit money into the account, 
and withdraw money from the account.
"""

"""
create an account money amount = 0
a function to return the current balance
then a function to deposit the money: check if the amount is positive
withdraw money: check the amount to see if it's positive and if the amount 
is enough to withdraw (specifiy the amount to withdraw)
"""

class BankAccount:
    def __init__(self):
        self.balance = 0

    def check_balance(self):
        return self.balance
    
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew: {amount}")
        elif amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("Insufficient funds for this withdrawal.")

# Example
# Create a bank account instance
new_account = BankAccount()

# Return the check balance
print("Current Balance:", new_account.check_balance())
# Expect 0

# Deposit money
new_account.deposit(100)                                    
print("Current Balance:", new_account.check_balance())
# Expect 100
new_account.deposit(-50)                                    #Expect an error message here
print("Current Balance:", new_account.check_balance())      #Expect no change
# Expect 100
new_account.deposit(0)                                      #Expect an warning message here
print("Current Balance when depositing 0:", new_account.check_balance())      #Expect no change
# Expect 100

# Widraw money
new_account.withdraw(50)
print("Current Balance:", new_account.check_balance())
# Expect 50
new_account.withdraw(200)                                   # Expect an error message here (amount > balance)
print("Current Balance:", new_account.check_balance())      #Expect no change
# Expect 50
new_account.withdraw(-30)                                   # Expect an error message here (amount < 0)
print("Current Balance:", new_account.check_balance())      #Expect no change
# Expect 50
new_account.withdraw(0)                                    # Expect an warning message here
print("Current Balance when withdrawing 0:", new_account.check_balance())      #Expect no change
# Expect 50


"""
Multiple accounts 
Unique ID (each account)
Have transaction among accounts

Have a list of accounts (objects from BankAccount)
When create an account, have an ID to itself
Checking account and HYSA account: when checking account => HYSA account (amount)
- Function withdraw from checking account (check the amount and balance)
- Function to deposit to HYSA account (if the withdraw function is successful)
- Function to check the balance of both accounts

"""