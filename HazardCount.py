# Asking for task
Action = input("Hello my name is nutello, what would you like me to do today?").strip().lower()

while True:
    Hazards = input("Are there any hazards in the way?").lower().strip()

    if Hazards in ("yes", "yeah", "yeh", "yas", "y"):
        break
    elif Hazards in ("no", "nope", "nah", "n"):
        break
    else:
        print("ERROR: please enter yes or no.")

# Move foward 5 steps, then check hazards - repeat until 20 steps
stepFoward = 5
while stepFoward <20:
    print(f"I have moved {stepFoward} steps")
    stepFoward += 5

    input("Is there any hazards in the way?")
    print(stepFoward)
# keep count
HazardCount = 1
while HazardCount < 3:
    print(f"I have encountered {HazardCount} hazards")
    if HazardCount == 3:
        break
    HazardCount += 1

