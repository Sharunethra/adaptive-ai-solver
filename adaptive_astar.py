import heapq
import pickle
import warnings

warnings.filterwarnings("ignore")

GOAL_STATE = [1,2,3,4,5,6,7,8,0]

# Load ML model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# Memory for adaptive learning
learned_heuristic = {}

def manhattan(state):
    distance = 0
    for i in range(9):
        if state[i] == 0:
            continue
        x1, y1 = divmod(i, 3)
        x2, y2 = divmod(state[i]-1, 3)
        distance += abs(x1 - x2) + abs(y1 - y2)
    return distance

def ml_heuristic(state):
    try:
        return max(0, model.predict([state])[0])
    except:
        return 0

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

def adaptive_astar(start):
    open_list = []
    heapq.heappush(open_list, (0, start))

    came_from = {}
    g_cost = {tuple(start): 0}

    nodes_explored = 0

    while open_list:
        _, current = heapq.heappop(open_list)
        nodes_explored += 1

        if current == GOAL_STATE:
            return reconstruct_path(came_from, current), nodes_explored

        for neighbor in get_neighbors(current):
            new_cost = g_cost[tuple(current)] + 1

            if tuple(neighbor) not in g_cost or new_cost < g_cost[tuple(neighbor)]:
                g_cost[tuple(neighbor)] = new_cost

                # 🔥 PRIORITY: learned > ML > Manhattan
                if tuple(neighbor) in learned_heuristic:
                    h = learned_heuristic[tuple(neighbor)]
                else:
                    man_h = manhattan(neighbor)
                    ml_h = ml_heuristic(neighbor)

                    # combine safely
                    h = min(man_h, ml_h if ml_h > 0 else man_h)

                priority = new_cost + h

                heapq.heappush(open_list, (priority, neighbor))
                came_from[tuple(neighbor)] = current

        # 🔥 LEARNING STEP (KEY DIFFERENCE)
        learned_heuristic[tuple(current)] = manhattan(current)

    return None, nodes_explored

def reconstruct_path(came_from, current):
    path = [current]
    while tuple(current) in came_from:
        current = came_from[tuple(current)]
        path.append(current)
    path.reverse()
    return path