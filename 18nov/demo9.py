#wap to reverse any digit integer no. using function
def revnum(n):
    rev = 0

    while n > 0:
        rem = n % 10
        rev = rev * 10 + rem
        n = n // 10

    print("Reverse number:", rev)


revnum(123)
revnum(4567)
revnum(98765)