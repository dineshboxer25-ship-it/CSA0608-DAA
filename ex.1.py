def top_k_scores(arr, k):
    arr = arr.copy()
    n = len(arr)

    if k > n:
        k = n

    for i in range(k):
        max_index = i

        for j in range(i + 1, n):
            if arr[j] > arr[max_index]:
                max_index = j

        arr[i], arr[max_index] = arr[max_index], arr[i]

    return arr[:k]


scores = [72,88,65,90,77,95,60,83,91,68]

print("Top 5 Scores:", top_k_scores(scores,5))
