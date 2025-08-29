class Account:
    def __init__(self,bal,acc):
        self.bal = bal
        self.acc = acc
        
    def debit(self,n):
            self.bal -= n
            print("money debited")
            print("total bal = ", self.total())
    
    def credit(self,n):
            self.bal += n
            print("money created")
            print("total bal = ", self.total())
    
    def total(self):
        return self.bal 
            
       

        
    
    
a1 = Account(12000,55566)
a1.debit(100)
a1.credit(1)