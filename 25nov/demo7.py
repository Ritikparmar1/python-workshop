#function overriding-
#base+derived class have same name function
class base:
    def display(self):
        print("base class called ")

class derived(base):
    def display(self):
        base.display(self)
        print("derived class called ")

obj=derived()
obj.display()