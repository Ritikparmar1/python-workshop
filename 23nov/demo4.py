#list comprehension
#its short or concise way to create a new list
#from an existing listt instead of writing 
#for loop 
a=[i*i for i in range(1,6)]
print(a)
b=[i for i in range(1,11) if i%2==0]
print(b)
c=[i for i in range(1,11) if i%2==0]
print(c)