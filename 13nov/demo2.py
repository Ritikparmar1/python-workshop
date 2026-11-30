#programe for atm transaction
balance=10000
while True:
    print("1 for check balance ")
    print("2 for deposite amount ")
    print("3 for withdraw amount ")
    print("0 for exit ")
    ch=int(input("enter your choice "))
    if(ch==1):
        print("balance: ",balance)
    elif(ch==2):
        amount=float(input("enter deposite amount "))
        if(amount>0):
            balance=balance+amount
            print("balance amount",balance)
        else:
            print("Invalid amount ")
    elif(ch==3):
        amount=float(input("enter withdraw amount "))
        if(amount<=0):
            print("Invalid amount ")
        elif(amount>balance):
            print("Insufficient amount ")
        else:
            balance=balance-amount
            print("balance amount ",balance)
    elif(ch==0):
        print("thank for using ritiks software")
        break
    else:
        print("Invalid choice")