#reverce

a=int(input("enter a number  : "))

temp=a
rev=0



while(a>0):
    digit=a%10
    rev=rev*10+digit
    a=a//10

if(temp==rev):
    print("reverce")
else:
    print("not reverce")        