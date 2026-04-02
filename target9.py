arr = [2, 7, 11,8,1,15]
length = len(arr)



# #sum of twoo =9
# target = 9
# for i in range (length):
#     for j in range (i+1, length):
#         if (arr[i]+arr[j]==target):
#             print(arr[i],"+",arr[j],"=",target)


# #rotate array 
# for i in range(length-1,-1,-1):#start,step,stop
#     print(arr[i])


#short array 
arr = [5, 2, 8, 1, 3]

n = len(arr)

for i in range(n):
    for j in range(i+1,n):
        if arr[i]>arr[j]:
            temp = arr[i]
            arr[i]=arr[j]
            arr[j]=temp
for i in range(n):
    print(arr[i])                


