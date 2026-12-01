class Account:
    def __init__(self, balance,acc_no):
        self.balance = balance
        self.acc_no = acc_no
        
    def debit(self, amount):
        self.balance += amount
        print("Rs",amount,"debited to your account")
        print("Your balance is Rs",self.get_balance())
        
    def credit(self, amount):
        self.balance -= amount
        print("Rs",amount,"credited to your account")
        print("Your balance is Rs",self.get_balance())

    def get_balance(self):
        return self.balance


a1 =Account(200,1)
a1.debit(100)
# print(a1.get_balance()) #300
a1.credit(50)
# print(a1.get_balance()) #250

# Rs 100 debited to your account
# Your balance is Rs 300
# Rs 50 credited to your account
# Your balance is Rs 250
