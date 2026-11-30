try:
 x=int(input("enter any no. "))
 y=int(input("enter any no. "))
 z=x/y
except ZeroDivisionError:
 print("no. must be >zero")
else:
 print(z)
finally:
 print("program ends here")