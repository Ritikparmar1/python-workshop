class product:
    def setdata(self,x,y):
        self.qty=x
        self.price=y
    def display(self):
        return(self.qty*self.price)
obj=product()
obj.setdata(35,2)
print(obj.display())

obj1=product()
obj1.setdata(35,200)
print(obj1.display())

obj2=product()
obj2.setdata(2,3000)
print(obj2.display())