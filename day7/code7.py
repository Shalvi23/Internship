#Q7.Create a class BankAccount with:
#account number balance Add methods to deposit 
#and withdraw money.

class BankAccount:
    def __init__(self, acc_no, balance):
        self.acc_no = acc_no
        self.balance = balance

    def deposite(self,amount):
        self.balance += amount

    def withdraw(self,amount):
        self.balance -= amount

    def display(self):
        print("Account no: ",self.acc_no)
        print("Balance: ",self.balance)

b = BankAccount(101,10000)
b.deposite(100)
b.withdraw(200)
b.display()
