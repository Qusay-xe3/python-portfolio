# fix_the_parser.py
LINE = "09:02 FAILED user=Admin ip=192.0.2.7"


def get_time(line):
    """Return the time: the first 5 characters."""
    #Semantic Error: should be line[0:5] to include the 5th character, not [0:4]
    return line[0:5]


def get_user(line):
    """Return the user name in lowercase."""
    start = line.find("user=") + 5
    end = line.find(" ", start)
    user = line[start:end]
    user.lower()
    #Semantic Error: The user.lower should be returned because the value in (user) is stored in it without the (.lower) attribute.
    return user.lower()


def is_failed(line):
    """Return True if the line reports a failed login."""
    #Semantic Error: The word must be exactly as it appears in line, (FAILED)
    return "FAILED" in line


def hide_first(user):
    """Return user with its first letter replaced by *."""
    #Runtime Error: strings are immutable, so item assignment fails; build a new string instead
    return "*" + user[1:5]
    


print(f"Time: {get_time(LINE)}")
print(f"User: {get_user(LINE)}")
print(f"Failed: {is_failed(LINE)}")
print(f"Hidden: {hide_first('admin')}")
#Runtime Error: len() is a built-in function, not a method on str
print(f"Length: {len(LINE)}")