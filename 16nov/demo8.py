a=["test","string"]
print(a)
print("-".join(a))

s="abc"
#s[0]="x"#immutable :type error
#print(s)
list1=list(s)
list1[0]="x"
print(list1)
s1="".join(list1)
print(s1)
s2=s.replace("a","x")
print(s2)

s3="test data"
print(s3.find("test"))#0for found
print(s3.find("xyz"))#-1for not found
