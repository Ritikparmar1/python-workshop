#single inheritance:- one vase class one derive
class area:
      def seta(self):
            self.a=2.5
            return(self.a)
class circle(area):
      def f1(self):
            self.r=area.seta(self)
            print(3.14*self.r*self.r)
obj=circle()
obj.f1()