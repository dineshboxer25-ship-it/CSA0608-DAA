def bubble_sort_hand(hand):
    hand = hand.copy()
    n = len(hand)
    passes = 0

    for i in range(n - 1):
        swapped = False
        passes += 1

        for j in range(n - i - 1):
            if hand[j] > hand[j + 1]:
                hand[j], hand[j + 1] = hand[j + 1], hand[j]
                swapped = True

        if not swapped:
            break

    return hand, passes


hand = [2,4,6,8,9,11,13]
hand.append(7)

sorted_hand, passes = bubble_sort_hand(hand)

print("Sorted Hand:", sorted_hand)
print("Passes:", passes)
