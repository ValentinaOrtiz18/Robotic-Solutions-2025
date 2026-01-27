stepCount_A = 0
stepCount_B = 0

# Path A: Right and Up

# Move Right
for _ in range(60):
    stepCount_A += 1
# Move Up
for _ in range(60):
    stepCount_A += 2

# Path B: Up and Right

# Move up
for _ in range(60):
    stepCount_B += 2
# Move Right
for _ in range(60):
    stepCount_B += 1

if stepCount_A > stepCount_B:
    print(f"Path B is shorter than path A with {stepCount_B}")
elif stepCount_B > stepCount_A:
    print(f"Path A is shorter than path B with {stepCount_A}")
else:
    print(f"Both paths are the same: path"
          f" B is {stepCount_B} and A is {stepCount_A}")