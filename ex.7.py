priority = {
    "ambulance": 1,
    "bus": 2,
    "car": 3
}

def bubble_sort_queue(queue):
    queue = queue.copy()
    n = len(queue)

    for i in range(n - 1):
        for j in range(n - i - 1):
            if priority[queue[j]] > priority[queue[j + 1]]:
                queue[j], queue[j + 1] = queue[j + 1], queue[j]

    return queue


queue = ["car", "car", "bus"]
queue.append("ambulance")

print(bubble_sort_queue(queue))
