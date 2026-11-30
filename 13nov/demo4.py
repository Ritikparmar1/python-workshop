#pattern program
n=int(input("enter the limit "))
for i in range(n,1,-1):
    if(i%2==0):#even no.
        #increasing order
        for j in range(1,i+1):
         print(j,end=" ")
        print()
    else:
        #desecending order
        for j in range(i-1,0,-1):
         print(j,end=" ")
        print()