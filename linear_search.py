def Linear_Search(arr, key):
    for i in range (len(arr)):
        if arr[i]==key:
            return i
    
    return -1

arr= [5,2,7,8,9,1,0]
ls=Linear_Search(arr, 10)

if ls == -1:
    print("Element not found")

else :
    print("Element found at location ", ls)