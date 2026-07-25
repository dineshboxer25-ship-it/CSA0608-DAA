import time

def selection_sort(arr):
    arr = arr.copy()
    n = len(arr)

    for i in range(n-1):
        min_index=i

        for j in range(i+1,n):
            if arr[j] < arr[min_index]:
                min_index=j

        arr[i],arr[min_index]=arr[min_index],arr[i]

    return arr


prices=[499,129,899,45,275,60,310,150]

start=time.time()

result=selection_sort(prices)

end=time.time()

print("Sorted Prices:",result)
print("Execution Time:",end-start,"seconds")
