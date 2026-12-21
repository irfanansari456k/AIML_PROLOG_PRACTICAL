# Practical 23: Tic-Tac-Toe using Minimax
# Human = X, Computer = O

board = [" "] * 9
WIN_LINES = [(0,1,2), (3,4,5), (6,7,8),
             (0,3,6), (1,4,7), (2,5,8),
             (0,4,8), (2,4,6)]

def winner(b):
    for a, c, d in WIN_LINES:
        if b[a] == b[c] == b[d] != " ":
            return b[a]
    return None

def minimax(b, is_max):
    result = winner(b)
    if result == "O": return 1
    if result == "X": return -1
    if " " not in b: return 0

    scores = []
    for i in range(9):
        if b[i] == " ":
            b[i] = "O" if is_max else "X"
            scores.append(minimax(b, not is_max))
            b[i] = " "
    return max(scores) if is_max else min(scores)

def best_move(b):
    best_score, move = -float("inf"), None
    for i in range(9):
        if b[i] == " ":
            b[i] = "O"
            score = minimax(b, False)
            b[i] = " "
            if score > best_score:
                best_score, move = score, i
    return move

def show(b):
    for r in range(0, 9, 3):
        print(" | ".join(b[r:r+3]))
        if r < 6: print("--+---+--")

print("Tic-Tac-Toe: You are X; computer is O.")
while True:
    show(board)
    try:
        pos = int(input("Choose position (1-9): ")) - 1
    except ValueError:
        print("Enter a number from 1 to 9."); continue
    if pos not in range(9) or board[pos] != " ":
        print("Invalid or occupied position."); continue
    board[pos] = "X"
    if winner(board) or " " not in board: break
    board[best_move(board)] = "O"
    if winner(board) or " " not in board: break

show(board)
result = winner(board)
print("You win!" if result == "X" else
      "Computer wins!" if result == "O" else "Draw!")
