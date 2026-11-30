#program for Grade calculator
name=input("enter your name ")
p=float(input("enter physics marks "))
c=float(input("enter chemistry marks "))
m=float(input("enter maths marks "))
total=p+c+m
per=total/3
if(per>=90 and per<=100):
    grade="A+"
elif(per>=80 and per<=90):
    grade="A"
elif(per>=70 and per<=80):
    grade="B"
elif(per>=60 and per<=70):
    grade="C"
elif(per>=50 and per<=60):
    grade="D"
else:
    grade="E"
print("Student Name: ",name)
print("Physics: ",p)
print("Chemistry: ",c)
print("maths: ",m)
print("percentage: ",per)
print("total marks: ",total)
print("Grade: ",grade)