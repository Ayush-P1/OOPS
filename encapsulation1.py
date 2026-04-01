class bank:
        def __init__(self, name, account, balance):
            self.name= name
            self.account= account
            self.balance= balance

        def credit(self, amount):
              self.amount=amount
              self.balance -= amount
              print("Rs", amount ,"is credited")
              print("the remaining amount =",self.balance_amount())

        def debit(self, amount):
              self.amount=amount
              self.balance += amount
              print("Rs",amount, "is credited")
              print("the remaining amount =",self.balance_amount())

        def balance_amount(self):
              return self.balance
        
acc1 = bank("sbi","savings",1000)
acc2 = bank("hdfc","current",1500) 

acc1.credit(1000)
acc2.credit(200)


