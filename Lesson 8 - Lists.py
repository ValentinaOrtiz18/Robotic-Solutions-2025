from operator import index
command_list = ["forward", "left", "right", "down", "up", "backwards"]

introduction = input("Hello, my name is Nutello. what is your name?").strip().lower()
print("Hello" , introduction)
Movements = input("what direction would you like me to go?").strip().lower()


if Movements in command_list:
    print("moving", Movements)
else:
    print("not moving")










#try:
    # This will cause an IndexError since index 10 doesn't exist
    #print(commands_list[9])
#except IndexError:
    #print("ERROR EXECUTING COMMANDS LIST - Index out of range")












# FOR PRINTING THE INDEX
# for i in range (len(commands_list)):
 #   print(commands_list[i], index(i))


