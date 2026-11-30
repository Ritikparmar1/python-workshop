# 2.wap for check string palindromeor not
def palindrome(s):
    rev = s[::-1]

    if s == rev:
        print("String is Palindrome")
    else:
        print("String is not Palindrome")


s = input("Enter a string: ")
palindrome(s)