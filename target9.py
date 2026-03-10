arr = [2, 7, 11,8,1, 15]

target = 9

length = len(arr)

for i in range(length):
    for j in range(i+1 , length):
        if arr[i]+arr[j]==target:
            print(arr[i],"+",arr[j],"=",target)