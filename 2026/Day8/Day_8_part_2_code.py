import math

def function():
    # Read input file
    with open("Day_8_input.txt", "r") as file:
        lines = file.readlines()

    seed = lines[0].split(":", 1)[1].strip()
    start = int(lines[1].split(":", 1)[1].strip())
    start = start + 100000000000000
    length = int(lines[2].split(":", 1)[1].strip())

    def get_char(index):
        # Calculate a character without generating the full seed
        while index >= len(seed):
            t = index - len(seed)

            # Find the iteration containing this index
            i = (math.isqrt(1 + 8 * t) - 1) // 2 + 1

            previous_length = len(seed) + (i - 1) * i // 2

            # Map the index back to the original seed
            index = 2 * i - 2 - (index - previous_length)

        return seed[index]

    # KDB: length # (start - 1) _ Seed
    output = "".join(
        get_char(start - 1 + j)
        for j in range(length)
    )

    return output


print(function())
