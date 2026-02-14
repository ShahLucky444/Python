class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def avg(self):
        sum=0
        for val in self.marks:
            sum+=val
            print("avgerage of ur marks is",sum/3)


s1=Student("lucky",[92,90,91])
s1.avg()
        