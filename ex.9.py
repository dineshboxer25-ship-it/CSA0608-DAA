def bubble_sort_plain(arr):
    arr = arr.copy()
    n = len(arr)
    comparisons = 0

    for i in range(n - 1):
        for j in range(n - i - 1):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr, comparisons


alerts = [2,1,3,2,1,4,3,2,5,1,2,3,4,1,2]

sorted_alerts, comp = bubble_sort_plain(alerts)

print("Sorted Alerts:", sorted_alerts)
print("Comparisons:", comp)
