class Account:
    def __init__(self,acc_no,acc_pass):
        self.acc_no = acc_no
        self.__acc_pass = acc_pass
        
    def reset_pass(self):
        print(self.__acc_pass) # access only in class
        
acc1 = Account(5757775,80908)
print(acc1.acc_no)
print(acc1.__acc_pass) # cannot access outside class
print(acc1.reset_pass())