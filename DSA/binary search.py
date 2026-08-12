def binarysearch(arr,x):
    left =0
    right=len(arr)-1
    while left <= right:
        mid = (left+right)//2
        if arr[mid]==x:
            return mid
        elif arr[mid]<x:
            left=mid+1
        else:
            right=mid-1
    return -1

           
print("the give some list of araay for biunary functio n search to testing")
y=8
x = [1,4,6,4,8,13,34,23,21,15]        
z=binarysearch(x,y)  
if z != -1:
    print("the array is in ",z)
else:
    print("invalid number")    
