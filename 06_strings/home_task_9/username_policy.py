#username_policy.py
#checks if a username is valid.

MIN_LENGTH = 3
MAX_LENGTH = 12


def clean(username):
    """Return the username stripped of spaces and in lowercase."""
    return username.strip().lower()


def bad_character(username):
    """Return the first character that is not a letter a digits  or '' if valid."""
    for ch in username:
        if not (ch.isalnum() or ch == "_"):
            return ch
    return ""



def policy_problem(username):
    """ Checks the username policy and returns the first problem found or '' if valid."""
    if len(username) < MIN_LENGTH or len(username) > MAX_LENGTH:
        return "length must be " + str(MIN_LENGTH) + " to " + st(MAX_LENGTH) + "."

    if not username[0].isalpha():
        return "it must start with a letter."

    bad = bad_character(username)
    if bad != "":
        return "the character " + bad + " is not allowed."
    return ""

raw_username = input("new username: ")
username = clean(raw_username)
problem = policy_problem(username)

if problem == "":
    print("Accepted [" + username + "].")
else:
    print("Rejected [" + username +  "]: " + problem)