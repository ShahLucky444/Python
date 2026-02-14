class Student:
    college="noah college" #class attribute
    def __init__(self,name,marks):
        self.name = name  #obj attr>>>>> class attr
        self.marks = marks
        print("new members....")


s1 = Student("lucky",95)
print(s1.name,s1.marks)

s1 = Student("bunny",84)
print(s1.name,s1.marks)

    
