# Read input from input.txt
with open("Day_3_input.txt", "r") as file:
    grid = [line.strip() for line in file if line.strip()]

# Get grid dimensions
rows = len(grid)
cols = len(grid[0])

# Store all tree positions in a set
trees = {
    (r, c)
    for r in range(rows)
    for c in range(cols)
    if grid[r][c] == '#'
}

count = 0

# Try every tree as the top-left corner
for r, c in trees:

    # Try every possible square size
    max_size = min(rows - r, cols - c)

    for d in range(1, max_size):

        # Check the remaining three corners
        if (
            (r, c + d) in trees and
            (r + d, c) in trees and
            (r + d, c + d) in trees
        ):
            count += 1

print("Total squares:", count)
