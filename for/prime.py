#prime number divide by itself or a

while True:
    a = int(input("Enter numbers: "))
    count=0

    for i in range (2,a):
       if a%i==0:
            count+=1
    if(count==0):
        print (a,"prime")         
    else:
     print(a,"not prime")
    
