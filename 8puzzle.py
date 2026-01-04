import heapq

# Goal state
GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

# Possible moves (index shifts)
MOVES = {
    0: [1, 3],
    1: [0, 2, 4],
    2: [1, 5],
    3: [0, 4, 6],
    4: [1, 3, 5, 7],
    5: [2, 4, 8],
    6: [3, 7],
    7: [4, 6, 8],
    8: [5, 7]
}

def manhattan(state):
    distance = 0
    for i in range(9):
        if state[i] != 0:
            goal_index = GOAL.index(state[i])
            distance += abs(i//3 - goal_index//3) + abs(i%3 - goal_index%3)
    return distance

def get_neighbors(state):
    neighbors = []
    zero = state.index(0)

    for move in MOVES[zero]:
        new_state = list(state)
        new_state[zero], new_state[move] = new_state[move], new_state[zero]
        neighbors.append(tuple(new_state))

    return neighbors

def a_star(start):
    pq = []
    heapq.heappush(pq, (manhattan(start), 0, start, []))
    visited = set()

    while pq:
        f, g, state, path = heapq.heappop(pq)

        if state == GOAL:
            return path + [state]

        if state in visited:
            continue
        visited.add(state)

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                heapq.heappush(
                    pq,
                    (g + 1 + manhattan(neighbor),
                     g + 1,
                     neighbor,
                     path + [state])
                )

    return None

# Example initial state
start_state = (
    1, 2, 3,
    4, 0, 6,
    7, 5, 8
)

solution = a_star(start_state)

# Print solution
if solution:
    print("Solution found!\n")
    for step in solution:
        print(step[0:3])
        print(step[3:6])
        print(step[6:9])
        print()
else:
    print("No solution exists.")
