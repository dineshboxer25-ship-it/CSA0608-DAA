def reorder_shelf(arr):
    arr = arr.copy()
    moves = 0
    n = len(arr)

    for i in range(n-1):
        min_index = i

        for j in range(i+1,n):
            if arr[j] < arr[min_index]:
                min_index = j

        if min_index != i:
            arr[i], arr[min_index] = arr[min_index], arr[i]
            moves += 1

    return arr,moves


books=[305,102,250,118,199,400,101]

sorted_books,moves=reorder_shelf(books)

print("Sorted Books:",sorted_books)
print("Physical Moves:",moves)
