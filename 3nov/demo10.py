#unpacking in tuple
name=("ram","ritu","anu","ravi","ayannsh")
print(name)
#(x,y,*z)=name
#(x,*y,z)=name
(*x,y,z)=name
print(x)
print(y)
print(z)