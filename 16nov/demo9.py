#program for count length of string withount len()
str1 = input("Enter a string: ")

vowels = 0
consonants = 0
total = 0

for i in str1:
    total = total + 1

    if i in "aeiouAEIOU":
        vowels = vowels + 1
    elif i.isalpha():
        consonants = consonants + 1

print("Total Length =", total)
print("Total Vowels =", vowels)
print("Total Consonants =", consonants)