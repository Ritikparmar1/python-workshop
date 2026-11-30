"""#user defined fuction
def demo():
    print("demo function called")

demo()#function calling
"""
def swap():
    a=int(input("enter first number"))
    b=int(input("enter second number"))
    print("before swap a=",a,"b=",b)
    c=a
    a=b
    b=c
    print("after swap a=",a,"b",b)
#function calling
swap()