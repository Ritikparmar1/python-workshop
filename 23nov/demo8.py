#Nested Function
#function within function called
#nested function
def outer():
    x=10
    def inner():
        print(x)
    inner()
outer()