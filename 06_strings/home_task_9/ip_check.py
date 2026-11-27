#ip_check.py

def is_valid_part(part):
    '''Return True if part is a valid IP address part, False otherwise.'''
    if part.isdigit() and int(part) <= 255:
        return True
    return False


def ip_problem(address):
    
    if address.count(".") != 3:
        return "it needs exactly 3 dots."

    for part in address.split("."):
        if part == "":
            return "a part is empty."
        if not is_valid_part(part):
            return f"{part} is not a number from 0 to 255."

    return ""


address = input("IPv4 address:").strip()
print(f"IPv4 address: {address}")

problem = ip_problem(address)
if problem == "":
        print(f"{address} is valid.")
else:
        print(f"Invalid: {problem}")