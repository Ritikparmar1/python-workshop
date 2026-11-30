#multilevel inheritance
class base1:
    def seta(self):
        self.a=100
        return(self.a)
class derived1:
    def setb(self):
        self.a=base1.seta(self)
        self.b=200
        return(self.a+self.b)
class derived2:
    def f1(self):
        self.t=derived1.setb(self)
        print(self.t/2)

obj=derived2()
obj.f1()