
from collections import defaultdict, deque
from itertools import permutations, product

# Read input
with open("Day_6_input.txt", "r") as f:
    lines = f.read().strip().splitlines()

# Build undirected graph
graph = defaultdict(set)

for line in lines:
    light, connections = line.split("-")
    light = int(light)

    for neighbor in map(int, connections.split(",")):
        graph[light].add(neighbor)
        graph[neighbor].add(light)


# BFS shortest paths
def bfs(start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances


# Find grid dimensions
corners = [
    node for node in graph
    if len(graph[node]) == 2
]

if len(corners) != 4:
    raise ValueError("Expected exactly four grid corners")

# Grid diameter
diameter = max(
    max(bfs(node).values())
    for node in corners
)

if diameter % 2:
    raise ValueError("Grid is not a square grid")

n = diameter // 2 + 1
side = n - 1

print("Grid dimensions:", n, "x", n)


# Known coordinates
anchors = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35)
}

# Precalculate distances from corners
corner_distances = {
    c: bfs(c) for c in corners
}

# Try every pair of adjacent corners
solutions = []

for c1, c2 in permutations(corners, 2):

    if corner_distances[c1][c2] != side:
        continue

    # Calculate local grid coordinates
    local = {}

    for node in graph:
        d1 = corner_distances[c1][node]
        d2 = corner_distances[c2][node]

        x = (d1 - d2 + side) // 2
        y = d1 - x

        local[node] = (x, y)

    # Try rotations, reflections and axis swaps
    for swap in (False, True):
        for sx, sy in product((1, -1), repeat=2):

            transformed = {}

            for node, (x, y) in local.items():
                if swap:
                    x, y = y, x

                transformed[node] = (sx * x, sy * y)

            # Determine translation from first anchor
            a = transformed[1]
            target_a = anchors[1]

            offset_x = target_a[0] - a[0]
            offset_y = target_a[1] - a[1]

            # Verify all three anchors
            valid = True

            for node, expected in anchors.items():
                x, y = transformed[node]

                actual = (
                    x + offset_x,
                    y + offset_y
                )

                if actual != expected:
                    valid = False
                    break

            if valid:
                solutions.append({
                    node: (
                        x + offset_x,
                        y + offset_y
                    )
                    for node, (x, y) in transformed.items()
                })


# Remove duplicate solutions
unique = {}

for solution in solutions:
    key = tuple(sorted(solution.items()))
    unique[key] = solution

if len(unique) != 1:
    raise ValueError(
        f"Expected one grid orientation, found {len(unique)}. "
        "Please check the input and grid assumptions."
    )

solution = next(iter(unique.values()))

# Answer
print("Coordinates of light 2026:", solution[2026])
