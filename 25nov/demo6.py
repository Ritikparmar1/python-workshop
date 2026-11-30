#operator overloading
class number:
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
    def __add__(self,other):
        self.x=self.x+other.x
        self.y=self.y+other.y
        return(self.x,self.y)
obj1=number(10,20)
obj2=number(30,40)
obj3=obj1+obj2  #calling of __add__()
print(obj1+obj2)