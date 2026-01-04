import math

def alphabeta(depth, node, is_max, values, alpha, beta):
    # Leaf node
    if depth == 3:
        return values[node]

    if is_max:
        best = -math.inf
        for i in range(2):
            val = alphabeta(depth + 1, node * 2 + i, False, values, alpha, beta)
            best = max(best, val)
            alpha = max(alpha, best)

            # PRUNING
            if beta <= alpha:
                break

        return best

    else:
        best = math.inf
        for i in range(2):
            val = alphabeta(depth + 1, node * 2 + i, True, values, alpha, beta)
            best = min(best, val)
            beta = min(beta, best)

            # PRUNING
            if beta <= alpha:
                break

        return best

# Leaf node values (example)
values = [3, 5, 6, 9, 1, 2, 0, -1]

result = alphabeta(
    depth=0,
    node=0,
    is_max=True,
    values=values,
    alpha=-math.inf,
    beta=math.inf
)

print("Optimal value:", result)
