#private variable double underscore
#protected varaible single underscore
class number:
    def f1(self):
        self.__x=10#private variable
        self._y=20
        print(self.__x)
        print(self._y)

obj=number()
obj.f1()
#print(obj.__x)