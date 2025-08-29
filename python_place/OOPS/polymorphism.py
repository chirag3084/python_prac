# print(1+2)
# print("chirag" + "surti")
# print([1+2+3] + [4+7+7])

class complex:
    def __init__(self,real,img):
        self.real = real
        self.img = img
        
    def show(self):
        print(self.real,"i + ",self.img,"j")
    
    def __add__(self,num2):
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return complex(newReal,newImg)
        

num1 = complex(3,4)
num1.show()

num2 = complex(4,5)
num2.show()
num3 = num1 + num2
num3.show()


