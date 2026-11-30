#multiple inheritance
#multiple base class and single derived class 
class base1:
    def seta(self):
        self.a=100
        return(self.a)
class base2:
    def setb(self):
        self.b=50
        return(self.b)
class derived(base1,base2):
    def f1(self):
        self.x=base1.seta(self)
        self.y=base2.setb(self)
        self.z=(self.x+self.y)/2
        print(self.z) 
obj=derived()
obj.f1()