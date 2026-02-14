class Account:
    def __init__(self,bal,acc):
        self.balance=bal
        self.account=acc

    def debit(self,amount):
        self.balance-=amount
        print("rs.",amount,"was debitted")
        print("total balance=",self.get_balance())

    def credit(self,amount):
        self.balance+=amount
        print("rs.",amount,"was credited")
        
    def get_balance(self):
        return self.balance
    
    acc1 = Account(10000,111111)
    acc1.debit(1000)
    acc1.credit(100)

    