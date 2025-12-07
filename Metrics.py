#   METRICS = invalid inputs, time spent in charge, time taken to complete a task

def robot_checks():
    invalid_inputs = 0
    time_charge = 0
    time_taskComplete = 0

print("simple robot checks - press 'q' to quit")
while True:
    cmd = input("press Enter for next action or 'q' to quit")
    if cmd == "q":
        break
