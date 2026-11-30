from abc import ABC,abstractmethod
class base(ABC):#abstract class
    @abstractmethod
    def display(self):
        pass
class derived(base):
    def display(self):
        print("display called")

obj=derived()
obj.display()