#program for reading a file
fp=open("myfile.txt","r")
s=fp.read()
#s=fp.read(4)
print("file content-",s)