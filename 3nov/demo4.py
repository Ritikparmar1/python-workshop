a=[10,20,5,6,3]
print("before sorting")
print(a)
for i in range(0,5):
    for j in range(0,5-1-i):
        if(a[j]>a[j+1]):
            temp=a[j]
            a[j]=a[j+1]
            a[j+1]=temp
print("after sorting ")
print(a)    
