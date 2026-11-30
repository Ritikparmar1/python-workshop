#create a new tuple
a=(10,20,30,40,50)
print(a)
#a.append(60)#Attribute error
#convert tuple in list
b=list(a)
b.append(60)
#convert list to tuple
a=tuple(b)
print(a)