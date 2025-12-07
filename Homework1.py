
# What does this robot do?

def pick_up_cup():
    print("Task: Picking up a pen")
# Open gripper and ensure it is indeed open
    gripper_open()
    if not gripper_is_open():
        print("ERROR: when trying to open gripper. Aborting task.")
        return False # exists the function

    lower_arm()
    if not arm_is_lowered():
        print("ERROR: when lowering arm. Aborting task.")
        return False

    close_gripper()
    if not gripper_is_closed():
        print("Error: when trying to close gripper. Aborting task.")
        return False

    if not gripper_has_object():
        print("ERROR: gripper has closed but no object is detected. Aborting task")
        gripper_open()
        return False

    raise_arm()
    if not arm_is_raised():
        print("ERROR: when trying to raise arm. Aborting task.")
        return  False
    print("SUCCESS: pen picked up securely and arm is raised.")
    return True








