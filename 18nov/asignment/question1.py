#1.wap for check palindrome no.
def palindrome(n):
    temp = n
    rev = 0

    while n > 0:
        rem = n % 10
        rev = rev * 10 + rem
        n = n // 10

    if temp == rev:
        print("Number is Palindrome")
    else:
        print("Number is not Palindrome")                      


n = int(input("Enter a number: "))
palindrome(n)