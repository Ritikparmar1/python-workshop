#list all operation
import sys
student=[]#empty list
while True:
    print("1 for add record")
    print("2 for display record")
    print("3 for remove all records")
    print("4 for total no. of data ")
    print("5 for delete last data")
    print("0 for exit")
    ch=int(input("enter your choice "))
    if(ch==1):
        rollno=int(input("enter roll no "))
        name=input("enter name ")
        marks=int(input("enter marks "))
        x=[rollno,name,marks]
        student.append(x)
        print("record added")
    elif(ch==2):
        for x in student:
            print(x)
    
    elif(ch==3):
        student.clear()
        print("data is clear")
    elif(ch==4):
    
        student.len()
        print("length of data is",student.len())
    elif(ch==5):
        student.pop()
        print("last data is deleted")
    elif(ch==0):
        sys.exit()
    else:
        print("invalid choice")
