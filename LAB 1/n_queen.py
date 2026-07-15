def is_safe(board, row, col, n):
    for i in range(col):
        if board[row][i] == "Q":
            return False

    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == "Q":
            return False
        i -= 1
        j -= 1

    i, j = row, col
    while i < n and j >= 0:
        if board[i][j] == "Q":
            return False
        i += 1
        j -= 1

    return True


def solve(board, col, n):
    if col == n:
        return True

    for row in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = "Q"

            if solve(board, col + 1, n):
                return True

            board[row][col] = 0

    return False


def print_board(board):
    for row in board:
        print(*row)


n = int(input("Enter value of N: "))

board = [["_"] * n for _ in range(n)]

if solve(board, 0, n):
    print("\nSolution:")
    print_board(board)
else:
    print("No Solution Exists")