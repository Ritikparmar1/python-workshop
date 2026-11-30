class product:
    #parametrized constructor
    def __init__(self,x,y):
        self.code=x
        self.name=y
    def show(self):
            print(self.code,self.name)
    def __del__(self):
         print("destructor called")
obj=product(101,"ritik")
obj.show()

obj1=product(102,"RItik")
obj1.show()
obj2=product(103,"Ritik")
obj2.show()


