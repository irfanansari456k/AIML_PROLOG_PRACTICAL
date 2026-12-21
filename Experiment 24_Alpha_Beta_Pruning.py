# Practical 24: Alpha-Beta Pruning
# Example game tree: root MAX, then MIN nodes.

def minimax(values, depth, index, maximizing, alpha, beta, stats):
    if depth == 0:
        stats["visited"] += 1
        return values[index]

    if maximizing:
        best = float("-inf")
        for child in range(2):
            value = minimax(values, depth-1, index*2+child,
                            False, alpha, beta, stats)
            best = max(best, value)
            alpha = max(alpha, best)
            if beta <= alpha:
                stats["pruned"] += (2 - child - 1) * (2 ** (depth-1))
                break
        return best
    else:
        best = float("inf")
        for child in range(2):
            value = minimax(values, depth-1, index*2+child,
                            True, alpha, beta, stats)
            best = min(best, value)
            beta = min(beta, best)
            if beta <= alpha:
                stats["pruned"] += (2 - child - 1) * (2 ** (depth-1))
                break
        return best

leaf_values = [3, 5, 6, 9, 1, 2, 0, -1]
stats = {"visited": 0, "pruned": 0}
answer = minimax(leaf_values, 3, 0, True,
                 float("-inf"), float("inf"), stats)
print("Optimal value:", answer)
print("Leaf nodes evaluated:", stats["visited"])
print("Estimated leaf nodes pruned:", stats["pruned"])
