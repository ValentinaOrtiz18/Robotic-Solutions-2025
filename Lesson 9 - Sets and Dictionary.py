from setuptools.command.rotate import rotate


def move_forward():
    for step in range(1, 20):
        print(f"I have moved {step} steps forward")
    print(step + 1)

move_forward()


def move_left():
        steps = 1
        while steps < 20:
            print(f"I have moved {steps} steps left")
            steps += 1
        print(steps)

move_left()

actions = {
    "Move1": def move_forward()
    "Move2": def move_left()
}

print(actions)
