#single inheritance
class Car:
    @staticmethod
    def start():
        print("car started...")

    @staticmethod
    def stop():
        print("car stoped..")

class bmw(Car):
    def __init__(self,brand):
        self.brand=brand


#multi level inheritance
class m5(bmw):
    def __init__(self,type):
        s1=m5("electric")
        s1.start()
        