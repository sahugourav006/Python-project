class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.balance=balance
    def deposit(self,amount):
        self.balance +=amount
    def withdraw(self,amount):
        self.balance -= amount
    def show(self):
        print(self.owner,self.balance)
acc=BankAccount("Gourav",500)
acc.deposit(200)
acc.withdraw(100)
acc.show()

             
