# Practical 12: Solve the N-Queens Problem using Backtracking
# AIM: Place N queens on an N x N chessboard so that no two queens
# attack each other (no same row, column, or diagonal).

def is_safe(board, row, col):
    # Check the same column in previous rows.
    for previous_row in range(row):
        if board[previous_row] == col:
            return False

        # Check both diagonals.
        if abs(board[previous_row] - col) == abs(previous_row - row):
            return False

    return True


def solve_n_queens(n, row=0, board=None):
    if board is None:
        board = []

    # All queens have been placed successfully.
    if row == n:
        return board.copy()

    # Try placing a queen in each column of the current row.
    for col in range(n):
        if is_safe(board, row, col):
            board.append(col)

            solution = solve_n_queens(n, row + 1, board)
            if solution is not None:
                return solution

            # Backtrack if this placement does not lead to a solution.
            board.pop()

    return None


def display_board(solution, n):
    if solution is None:
        print("No solution exists.")
        return

    print("\nN-Queens Solution:")
    for row in range(n):
        line = []
        for col in range(n):
            line.append("Q" if solution[row] == col else ".")
        print(" ".join(line))


try:
    n = int(input("Enter the value of N (minimum 1): "))
    if n < 1:
        print("Please enter a positive integer.")
    else:
        result = solve_n_queens(n)
        display_board(result, n)
except ValueError:
    print("Invalid input. Please enter an integer.")
