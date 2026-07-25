def bubble_sort_frames(arr):
    arr = arr.copy()
    n = len(arr)

    print("Initial:", arr)

    for i in range(n - 1):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

        print("Pass", i + 1, ":", arr)


bubble_sort_frames([5,1,4,2,8])
