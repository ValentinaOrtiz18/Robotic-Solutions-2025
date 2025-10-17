name = input("Hello, my name is Nutello. What is your name?").strip().lower()
obstacle = input("is there any obstacle in the way?").strip().lower()
print(f"sure, {name} thank you for telling me" )
is_yes = obstacle in ("yes", "yeah", "yeh", "yas")
is_no = obstacle in ("no", "nope", "nah")
if is_yes:
    print("Abort mission obstacle in my way")
elif is_no:
    print("Start mission no obstacle in my way")
else:
    print("please answer yes or no")

















