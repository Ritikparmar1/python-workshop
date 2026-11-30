#to remove duplicate in list
a=[10,20,30,20,30,30,40,20]
print(a)
b=[]#empty list
for x in a:
    if a.count(x)>1 and x not in b:
        b.append(x)
print("element is list b")
print(b)