import sys 
student=[]

while True:
    print("1 for add")
    print("2 for display")
    print("3 for clear")
    print("0 for exit")
    ch=int(input("enter your choice"))
    if(ch==1):
        name=input("enter name")
        age=input("enter age")
        marks=input("enter marks")
        x=[name,age,marks]
        student.append(x)
        print("student added")
    elif ch==2: 
        if len(student)==0:
            print("No student record found")
        else:
            print("\n---Student Records---")
            for x in student:
                print("Name:", x[0])
                print("Age:", x[1])
                print("Marks:", x[2])
                print("------------------") 
    elif(ch==3):
        student.clear()
        print("data is clear")
    elif(ch==0):
        sys.exit()
    else:
        print("invalid choice")