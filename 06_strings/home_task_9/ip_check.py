#ip_check.py
#Validates an IPv4 address and prints if it is valid or shows the first error.

def is_valid_part(part):
    """ checks if a part contains only digits and is between 0 and 255."""
    if part.isdigit() and int(part) <= 255:
        return True
    else:
        return False


def ip_problem(address):
    """checks the ipv4 address and returns the first error or empty string if valid"""
    if address.count(".") != 3:
        return "Invalid: it needs exactly 3 dots."

    parts = address.split(".")
    for part in parts:
        if part == "":
            return "Invalid: a part is empty."
        if not is_valid_part(part):
            return "Invalid: " +part + "is not a number from 0 to 255."

    return ""

address = input("IPv4 address: ").strip()
problem = ip_problem(address)

if problem == "":
    print(address + " is valid.")
else:
    print(problem)
