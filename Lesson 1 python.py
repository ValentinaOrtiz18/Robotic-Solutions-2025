name = input("Hello, my name is Nutello. What is your name?").strip().lower()

obstacle = input("is there any obstacle in the way?").strip().lower()

print(f"sure, {name} thank you for telling me" )

is_yes = obstacle in ("yes", "yeah", "yeh", "yas", "y")
is_no = obstacle in ("no", "nope", "nah", "n")
is_maybe = obstacle in ("maybe", "idk", "not sure", "I don't know")

if is_yes:
    print("Abort mission obstacle in my way")
elif is_no:
    print("Start mission no obstacle in my way")
elif is_maybe:
    print("please answer yes or no")
else:
    print("I didn't understand your answer")

specified_input = is_no or is_maybe or is_yes
for i in range (specified_input):
    print(i)
if i != specified_input:
    print("no movement until valid")
















