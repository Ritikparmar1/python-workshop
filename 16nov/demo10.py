#program for string reverse
s=input("enter any string ")
print("before reverse-",s)
rev=""
for i in s:
    rev=i+rev
print(rev)
#string palindrome checking
if(rev==s):
    print("string is pallindrome")
else:
    print("string not pallindrome")