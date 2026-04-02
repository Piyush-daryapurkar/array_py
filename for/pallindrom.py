#pallindriome 

a=int(input("enter num : "))


temp=a
rev=0

while(a>0):
    b=a%10
    rev=rev*10+b
    a=a//10

if(temp==rev):
    print("pallindriom")
else:
    print("not pallindrom")        