try:
    student={"roll no":1,"name":"xyz"}
    print(student["city"])
except KeyError:
    print("key not found")