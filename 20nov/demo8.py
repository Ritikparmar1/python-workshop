try:
 fp=open("student1.txt","r")
 s=fp.read()
except FileNotFoundError:
 print("file not found")
else:
 print("")
