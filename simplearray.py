arr=[1,4,7,8,9,8,7,4,4,7]
length = len(arr)
target = 9
# print(length)
for i in range(length):
    for j in range(i+1,length):
        if(arr[i]+arr[j]==target):
            print(arr[i],"+",arr[j],"=",target)
