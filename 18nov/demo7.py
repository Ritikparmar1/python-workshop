#Arbitary argument(*args)list function
def addition(*x):
    print(type(x))
    print(sum(x))

addition(100)
addition(100,200)
addition(100,200,300)
addition(100,200,300,400)