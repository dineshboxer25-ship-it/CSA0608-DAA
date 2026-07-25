# Kadane's Algorithm

arr = [-2, -3, 4, -1, -2, 1, 5, -3]

max_current = max_global = arr[0]

for i in range(1, len(arr)):
    max_current = max(arr[i], max_current + arr[i])
    max_global = max(max_global, max_current)

print(max_global)
