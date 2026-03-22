import random
import csv
from astar import astar

GOAL = [1,2,3,4,5,6,7,8,0]

def get_neighbors(state):
    neighbors = []
    idx = state.index(0)
    x, y = divmod(idx, 3)

    moves = [(-1,0),(1,0),(0,-1),(0,1)]

    for dx, dy in moves:
        nx, ny = x+dx, y+dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_idx = nx*3 + ny
            new_state = state[:]
            new_state[idx], new_state[new_idx] = new_state[new_idx], new_state[idx]
            neighbors.append(new_state)

    return neighbors

def generate_state(depth=10):
    state = GOAL[:]
    for _ in range(depth):
        state = random.choice(get_neighbors(state))
    return state

data = []

for _ in range(300):  # increase samples
    state = generate_state(random.randint(5, 20))

    path = astar(state)

    if path:
        cost = len(path) - 1
        from adaptive_astar import manhattan

        features = state + [manhattan(state)]
        data.append(features + [cost])

with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([f"x{i}" for i in range(9)] + ["cost"])
    writer.writerows(data)

print("Better dataset generated!")