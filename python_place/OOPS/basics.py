class Student:
    college_name = "RNGPIT"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        print("create")
        
    def welcome(self):
        print("welcome",self.name)
        
    def get_marks(self):
        return self.marks

s1 = Student("karan", 98)
print(s1.name)
print(s1.marks)
print(s1.college_name)
s1.welcome()
print("your marks is :",s1.get_marks())

# s2 = Student("arjun", 90)
# print(s2.name)
# print(s2.marks)
# print(s2.college_name)
