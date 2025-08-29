class Student:
    def __init__(self,name,marks):
        self.name = name 
        self.marks = marks
        
    @staticmethod
    def hello():
        print("v")
    
    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print(self.name,"your average marks is :", sum / 3)
s1 = Student('tommy',[78,45,56])
s1.get_avg()
s1.hello()
