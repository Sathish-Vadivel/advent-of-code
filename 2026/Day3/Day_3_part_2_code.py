
# Read input from input.txt
with open("Day_3_input.txt", "r") as file:
    grid = [line.strip() for line in file if line.strip()]

# Store all tree coordinates in a set
trees = {
    (r, c)
    for r, row in enumerate(grid)
    for c, ch in enumerate(row)
    if ch == '#'
}

count = 0

# Choose two trees as one side of a square
for r1, c1 in trees:
    for r2, c2 in trees:

        dr = r2 - r1
        dc = c2 - c1

        # Skip the same tree
        if dr == 0 and dc == 0:
            continue

        # Rotate the side vector by 90 degrees
        rr = -dc
        rc = dr

        # Calculate the remaining two corners
        p3 = (r1 + rr, c1 + rc)
        p4 = (r2 + rr, c2 + rc)

        # Check whether both corners contain trees
        if p3 in trees and p4 in trees:
            count += 1

# Each square is counted four times
answer = count // 4

print("Total squares:", answer)
