
# Menu Driven Program to Find Different Areas

print("1. Area of Circle")
print("2. Area of Rectangle")
print("3. Area of Square")
print("4. Area of Triangle")

ch = int(input("Enter your choice: "))

if ch == 1:
    r = float(input("Enter radius: "))
    area = 3.14 * r * r
    print("Area of Circle =", area)

elif ch == 2:
    l = float(input("Enter length: "))
    b = float(input("Enter breadth: "))
    area = l * b
    print("Area of Rectangle =", area)

elif ch == 3:
    s = float(input("Enter side: "))
    area = s * s
    print("Area of Square =", area)

elif ch == 4:
    b = float(input("Enter base: "))
    h = float(input("Enter height: "))
    area = 0.5 * b * h
    print("Area of Triangle =", area)

else:
    print("Invalid Choice")
