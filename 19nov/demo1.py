#from keys():- this method removes duplicate
#data from list
a=[10,20,30,10,20,30,40,50]
print(a)
x=list(dict.fromkeys(a))
print(x)
