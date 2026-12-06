
from collections import defaultdict, deque

# Read puzzle input
with open("Day_6_input.txt", "r") as file:
    lines = file.read().strip().splitlines()

# Build an undirected graph
graph = defaultdict(list)

for line in lines:
    light, connections = line.split("-")
    light = int(light)

    for neighbor in connections.split(","):
        neighbor = int(neighbor)

        graph[light].append(neighbor)
        graph[neighbor].append(light)


# BFS to calculate the maximum distance from a node
def bfs(start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return max(distances.values())


# Find the node with minimum eccentricity
center_light = None
minimum_distance = float("inf")

for light in graph:
    distance = bfs(light)

    if distance < minimum_distance:
        minimum_distance = distance
        center_light = light

print("Center light ID:", center_light)
