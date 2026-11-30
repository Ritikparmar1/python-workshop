x=10#global variable
print("x= ",x)
def demo():
    global y
    global x
    x+=10
    y=20#local variable
    print("inside function x= ",x)
    print("inside function y= ",y)
demo()
print("outside function y= ",y)
print("after change x= ",x)