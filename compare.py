from astar import astar
from adaptive_astar import adaptive_astar

# Count nodes explored for normal A*
def astar_with_count(start):
    import heapq

    GOAL_STATE = [1,2,3,4,5,6,7,8,0]

    def manhattan(state):
        distance = 0
        for i in range(9):
            if state[i] == 0:
                continue
            x1, y1 = divmod(i, 3)
            x2, y2 = divmod(state[i]-1, 3)
            distance += abs(x1 - x2) + abs(y1 - y2)
        return distance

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

    open_list = []
    heapq.heappush(open_list, (0, start))

    g_cost = {tuple(start): 0}
    came_from = {}

    nodes_explored = 0

    while open_list:
        _, current = heapq.heappop(open_list)
        nodes_explored += 1

        if current == GOAL_STATE:
            path = []
            while tuple(current) in came_from:
                path.append(current)
                current = came_from[tuple(current)]
            path.append(start)
            path.reverse()
            return path, nodes_explored

        for neighbor in get_neighbors(current):
            new_cost = g_cost[tuple(current)] + 1

            if tuple(neighbor) not in g_cost or new_cost < g_cost[tuple(neighbor)]:
                g_cost[tuple(neighbor)] = new_cost
                priority = new_cost + manhattan(neighbor)
                heapq.heappush(open_list, (priority, neighbor))
                came_from[tuple(neighbor)] = current

    return None, nodes_explored


# TEST COMPARISON
def is_solvable(state):
    inv = 0
    arr = [x for x in state if x != 0]
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[i] > arr[j]:
                inv += 1
    return inv % 2 == 0
if __name__ == "__main__":
    start = [1,2,3,5,0,6,4,7,8]
    # ✅ CHECK BEFORE RUNNING
    if not is_solvable(start):
        print("Puzzle is not solvable")
        exit()
    print("Initial State:", start)

    # Normal A*
    path1, nodes1 = astar_with_count(start)

    # Adaptive A*
    path2, nodes2 = adaptive_astar(start)

    print("\n--- Normal A* ---")
    print("Steps:", len(path1)-1)
    print("Nodes explored:", nodes1)

    print("\n--- Adaptive A* (ML) ---")
    print("Steps:", len(path2)-1)
    print("Nodes explored:", nodes2)