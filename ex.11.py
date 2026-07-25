def insert_updated_score(board, score):
    board = board.copy()
    board.append(score)

    i = len(board) - 2

    while i >= 0 and board[i] < score:
        board[i + 1] = board[i]
        i -= 1

    board[i + 1] = score
    return board


leaderboard = [980, 875, 760, 690, 500]

updated = insert_updated_score(leaderboard, 820)

print("Updated Leaderboard:")
print(updated)
