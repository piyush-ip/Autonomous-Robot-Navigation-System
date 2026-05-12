from collections import deque
import heapq
import random


FREE = 0
OBSTACLE = 1

MOVES = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1),
]

ALGORITHM_LABELS = {
    "a_star": "A*",
    "bfs": "BFS",
    "dfs": "DFS",
    "uniform_cost_search": "Uniform Cost Search",
}

GRID_ROWS = 10
GRID_COLS = 10
DEFAULT_OBSTACLE_PROBABILITY = 0.2
MAX_GRID_RETRIES = 100


def create_static_grid():
    grid = [[FREE for _ in range(GRID_COLS)] for _ in range(GRID_ROWS)]

    obstacles = [
        (1, 3), (2, 3), (3, 3), (4, 3),
        (5, 3), (5, 4), (5, 5), (5, 6),
        (2, 7), (3, 7), (4, 7),
        (7, 1), (7, 2), (7, 3), (7, 4),
        (7, 8),
        (8, 8),
        (8, 7),
    ]

    for row, col in obstacles:
        grid[row][col] = OBSTACLE

    return grid


def create_grid():
    return create_static_grid()


def create_probability_grid(start, goal, obstacle_probability=DEFAULT_OBSTACLE_PROBABILITY):
    grid = [[FREE for _ in range(GRID_COLS)] for _ in range(GRID_ROWS)]

    for row in range(GRID_ROWS):
        for col in range(GRID_COLS):
            position = (row, col)
            if position == start or position == goal:
                continue

            if random.random() < obstacle_probability:
                grid[row][col] = OBSTACLE

    return grid


def print_grid(grid, start, goal, path=None):
    path_cells = set(path or [])

    for row in range(len(grid)):
        symbols = []
        for col in range(len(grid[0])):
            position = (row, col)

            if position == start:
                symbols.append("S")
            elif position == goal:
                symbols.append("G")
            elif grid[row][col] == OBSTACLE:
                symbols.append("X")
            elif position in path_cells:
                symbols.append("*")
            else:
                symbols.append(".")

        print(" ".join(symbols))


def get_neighbors(grid, position):
    rows = len(grid)
    cols = len(grid[0])
    row, col = position
    neighbors = []

    for row_change, col_change in MOVES:
        new_row = row + row_change
        new_col = col + col_change

        if 0 <= new_row < rows and 0 <= new_col < cols:
            if grid[new_row][new_col] != OBSTACLE:
                neighbors.append((new_row, new_col))

    return neighbors


def reconstruct_path(came_from, start, goal):
    if goal not in came_from and goal != start:
        return None

    current = goal
    path = [current]

    while current != start:
        current = came_from[current]
        path.append(current)

    path.reverse()
    return path


def bfs(grid, start, goal):
    queue = deque([start])
    visited = {start}
    came_from = {}

    while queue:
        current = queue.popleft()

        if current == goal:
            return reconstruct_path(came_from, start, goal)

        for neighbor in get_neighbors(grid, current):
            if neighbor not in visited:
                visited.add(neighbor)
                came_from[neighbor] = current
                queue.append(neighbor)

    return None


def dfs(grid, start, goal):
    stack = [start]
    visited = {start}
    came_from = {}

    while stack:
        current = stack.pop()

        if current == goal:
            return reconstruct_path(came_from, start, goal)

        for neighbor in get_neighbors(grid, current):
            if neighbor not in visited:
                visited.add(neighbor)
                came_from[neighbor] = current
                stack.append(neighbor)

    return None


def uniform_cost_search(grid, start, goal):
    priority_queue = []
    heapq.heappush(priority_queue, (0, start))

    came_from = {}
    cost_so_far = {start: 0}
    visited = set()

    while priority_queue:
        current_cost, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            return reconstruct_path(came_from, start, goal)

        for neighbor in get_neighbors(grid, current):
            new_cost = current_cost + 1

            if new_cost < cost_so_far.get(neighbor, float("inf")):
                cost_so_far[neighbor] = new_cost
                came_from[neighbor] = current
                heapq.heappush(priority_queue, (new_cost, neighbor))

    return None


def heuristic(position, goal):
    row1, col1 = position
    row2, col2 = goal
    return abs(row1 - row2) + abs(col1 - col2)


def a_star(grid, start, goal):
    priority_queue = []
    heapq.heappush(priority_queue, (0, start))

    came_from = {}
    g_score = {start: 0}
    visited = set()

    while priority_queue:
        _, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            return reconstruct_path(came_from, start, goal)

        for neighbor in get_neighbors(grid, current):
            tentative_g_score = g_score[current] + 1

            if tentative_g_score < g_score.get(neighbor, float("inf")):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g_score
                f_score = tentative_g_score + heuristic(neighbor, goal)
                heapq.heappush(priority_queue, (f_score, neighbor))

    return None


def show_result(grid, start, goal, path, algorithm_name):
    print(f"\nAlgorithm used: {algorithm_name}")

    if path is None:
        print("No Path Found")
        print_grid(grid, start, goal)
        return

    print(f"Path found: {path}")
    print(f"Number of steps: {len(path) - 1}")
    print_grid(grid, start, goal, path)


def serialize_path(path):
    return [[row, col] for row, col in path] if path else []


def serialize_cells(grid, value):
    cells = []
    for row_index, row in enumerate(grid):
        for col_index, cell in enumerate(row):
            if cell == value:
                cells.append([row_index, col_index])
    return cells


def run_algorithms(grid, start, goal):
    algorithms = {
        "a_star": a_star,
        "bfs": bfs,
        "dfs": dfs,
        "uniform_cost_search": uniform_cost_search,
    }

    result_items = []
    for algorithm_key, algorithm in algorithms.items():
        path = algorithm(grid, start, goal)
        result_items.append(
            {
                "key": algorithm_key,
                "label": ALGORITHM_LABELS[algorithm_key],
                "path": serialize_path(path),
                "steps": len(path) - 1 if path else None,
                "path_found": path is not None,
            }
        )

    return result_items


def build_results(grid=None):
    start = (0, 0)
    goal = (9, 9)
    grid = grid or create_grid()
    result_items = run_algorithms(grid, start, goal)

    return {
        "title": "Autonomous Robot Navigation System",
        "grid_size": {"rows": len(grid), "cols": len(grid[0])},
        "start": list(start),
        "goal": list(goal),
        "grid": grid,
        "obstacles": serialize_cells(grid, OBSTACLE),
        "algorithms": result_items,
    }


def build_probability_results(obstacle_probability=DEFAULT_OBSTACLE_PROBABILITY):
    start = (0, 0)
    goal = (9, 9)

    for _ in range(MAX_GRID_RETRIES):
        grid = create_probability_grid(start, goal, obstacle_probability)
        result_items = run_algorithms(grid, start, goal)
        if any(item["path_found"] for item in result_items):
            return {
                "title": "Autonomous Robot Navigation System",
                "grid_size": {"rows": len(grid), "cols": len(grid[0])},
                "start": list(start),
                "goal": list(goal),
                "grid": grid,
                "obstacles": serialize_cells(grid, OBSTACLE),
                "algorithms": result_items,
                "obstacle_probability": obstacle_probability,
            }

    raise RuntimeError("Unable to generate a solvable grid with the current obstacle probability.")


def main():
    grid = create_grid()
    start = (0, 0)
    goal = (9, 9)

    print("Initial Grid:")
    print_grid(grid, start, goal)

    a_star_path = a_star(grid, start, goal)
    show_result(grid, start, goal, a_star_path, "A*")

    bfs_path = bfs(grid, start, goal)
    show_result(grid, start, goal, bfs_path, "BFS")

    dfs_path = dfs(grid, start, goal)
    show_result(grid, start, goal, dfs_path, "DFS")

    ucs_path = uniform_cost_search(grid, start, goal)
    show_result(grid, start, goal, ucs_path, "Uniform Cost Search")


if __name__ == "__main__":
    main()
