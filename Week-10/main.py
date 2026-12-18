'''Create a bank aconut program in python using a class that manages
money from different users. your code should allows the user to open an account with their name 
and a starting balance add money through a deposit function (only if the amiunt is positive.) and take money out
through a withdraw function (only if they have enough funds). finally include a way to check the balance at any 
time ensuring all money amounts are  displayed clearly with two decimal places.'''


class BankAccount:
    '''Bank account for users'''
    def __init__(self,name,StartingBalance=0):
        self.name = name
        self.balance = StartingBalance
        print(f"Account has been successfuly created for {self.name}.")
        print(f"Starting Balance: Rs.{self.balance:.2f}")
        
    def deposit(self,amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: Rs.{amount:.2f}")
            print(f"New Balance: Rs.{self.balance:.2f}")
        else:
            print(f"Amount must be positive. You entered {amount:.2f}")
    
    def withdraw(self,amount):
        if amount > self.balance:
            print(f"Insufficient Amount! Your Balance: Rs.{self.balance:.2f}")
            
        elif amount <= 0:
            print(f"Withdrawal Amount must be positive.")
            
        else:
            self.balance -= amount
            print(f"Withdrew: Rs.{amount:.2f}")
            print(f"New Balance: Rs.{self.balance:.2f}")
            
    def check_balance(self):
        print(f"Account Holder: {self.name}")
        print(f"Current Balance: Rs.{self.balance:.2f}")
    
#Create Account for user
account1 = BankAccount("Kritika", 0)
  
#Deposit Amount  
account1.deposit(10000)

#Invalid Deposit 
account1.deposit(-1000)
    
#Withdraw
account1.withdraw(5000)
    
#Invalid Withdraw
account1.withdraw(100000)

#Check Balance 
account1.check_balance()