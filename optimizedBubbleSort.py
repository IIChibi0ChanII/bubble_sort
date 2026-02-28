def bubbleSort(arr):
    if not arr:
        return -1
    n = len(arr)
    for i in range(n):
        swap = False
        for j in range(0,n-i-1):
            if arr[j] > arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
                swap = True
        if swap == False:
            break


            


arr = [8,4,3,-7,2,4,6,1,0]
bubbleSort(arr)
print(arr)