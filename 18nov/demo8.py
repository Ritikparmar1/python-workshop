#arbitary keyword argument list function
def product(**p):
    print(type(p))
    print(p)

product(code=1,name="cpu",qty=3,price=250000)