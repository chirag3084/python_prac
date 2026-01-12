class Student:
    def st(self,fname,lname,age,section):
        self.fname = fname
        self.lname = lname
        self.age = age
        self.section = section
        
# creating a new object
stu1 = Student()
stu1.st("Sara", "Ansh", 22, "A2")
print(stu1.age)