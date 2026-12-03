# DSA in python started , jay mata di 
arr = [i for i in range(0,5)] 
left ,right = 0,len(arr)-1
print(arr)

while left<right:
    arr[left],arr[right]= arr[right],arr[left]
    left+=1
    right-=1
    print(arr)



# swap