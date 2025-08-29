class Student:
    def __init__(self,name,mark1,mark2,mark3,subject1,subject2,subject3):
        self.name = name
        self.mark1 = mark1
        self.mark2= mark2
        self.mark3 = mark3
        self.subject1 = subject1
        self.subject2 = subject2
        self.subject3 = subject3
        
    def avg(self):
        a = self.mark1 + self.mark2 + self.mark3 + self.mark1 + self.mark2 + self.mark3/3
        self.a = a
        return a 
        
   
    
   
        
        
        
s1 = Student("kiran",88,78,67,"coa","maths","df")
print(s1.name)
print(s1.subject1)
print(s1.subject2)
print(s1.subject3)
print(s1.mark1)
print(s1.mark2)
print(s1.mark3)
print(s1.avg())

s2 = Student("suresh",88,22,77,"coa","maths","df")
print(s2.name)
print(s2.subject1)
print(s2.subject2)
print(s2.subject3)
print(s2.mark1)
print(s2.mark2)
print(s2.mark3)
print(s2.avg())




print(s2.avg() + s2.avg())

