
# Find Duplicate Elements in List

list1 = [10, 20, 30, 20, 40, 10, 50]

for i in range(len(list1)):
    for j in range(i + 1, len(list1)):
        if list1[i] == list1[j]:
            print("Duplicate element =", list1[i])
            break
