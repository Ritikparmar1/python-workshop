#program for student
students=[]#empty list
while True:
    print("1 for add student record")
    print("2 for display all record")
    print("3 for search")
    print("0 for exit")
    ch=int(input("enter your choice "))

    if(ch==1):
        name=input("enter student name")
        marks=[]#empty list
        for i in range(3):
            m=float(input("enter your marks"))
            marks.append(m)
        total=sum(marks)
        per=total/3
        #empty dictionary
        student={"name":name,"marks":marks,"total":total,"per":per}
        #append dictionary data into list
        students.append(student)
        print("student record added")
    elif(ch==2):
        if(len(students)==0):
            print("record is not found")
        else:
            for x in students:
                print(x["name"])
                print(x["marks"])
                print(x["per"])
    elif(ch==3):
     search=input("enter record to be search")
     found=False

    for s in students:
        if(s["name"]==search):
            print("Record found")
            print("Name:",s["name"])
            print("Marks:",s["marks"])
            print("Total:",s["total"])
            print("Percentage:",s["per"])
            found=True
            break

    if(found==False):
        print("Record not found")
    else:
        print("invalid choice")