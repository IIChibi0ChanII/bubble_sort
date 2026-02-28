def bubbleSort(arr):
    if not arr:
        return -1
    j = 0
    while j != len(arr):
        
        for i in range((len(arr)-1)):
            if arr[i] > arr[i+1]:
                arr[i],arr[i+1] = arr[i+1],arr[i]
                
        j += 1
    return arr

            


arr = [8,4,3,-7,2,4,6,1,0]
print(bubbleSort(arr))