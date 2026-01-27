import random

# 4x4 grid
room = [
    [1, 1, 1],
    [1, 1, 1],
    [1, 1, 1]
]

# Robot Position
row = 0
col = 0
steps = 0

print("Hello, I am a simple robot vacuum")
print("Starting at 0,0")


# cannot go for more than 10 steps
while steps < 10:
    print(f"I am at Step {steps + 1}")

    # Clean current cells
    if room[row] [col] == 1:
        room[row][col] = 0
        print(f" if grid is 0 it means cleaned")



