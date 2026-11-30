#function overloading 
from multipledispatch import dispatch
@dispatch(int)
def add(x):
    print(x+x)
@dispatch(int,float)
def add(x,y):
    print(x+y)

add(10)
add(10,2.3)