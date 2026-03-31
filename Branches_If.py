def hint_username(username):
    if len(username) < 3:
        print("Invalid username. Must be at least 3 characters long")

hint_username("Ma")

def hint_username_(username):
    if len(username) < 3:
        print("Invalid username. Must be at least 3 characters long")
    else:
        print("Valid username")

hint_username_("Madhu")

def is_even(number):
    if number % 2 == 0:
        return True
    return False

print(is_even(3))

def hint_user(username):
    if len(username) < 3:
        print("Invalid username. Must be at least 3 characters long")
    elif len(username) > 15:
        print("Invalid username. Must be at most 15 characters long")
    else:
        print("Valid username")
hint_user("MAdhupriyaMuralidahran")