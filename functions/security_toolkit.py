#security_toolkit.py

from encodings.punycode import digits


MIN_LENGTH = 8

def border(width):
    """Return a border of the given width."""
    print("+" + "-" * width + "+")


def show_box(text):
    """Display a box around the given text."""
    border(len(text))
    print (f"|{text}|")
    border(len(text))


def show_menu():
   """Display the menu of options."""
   print("SECURITY TOOLKIT")
   print("1. Check a port")
   print("2. Check a password")
   print("3. PIN guessing time")
   print("q. Quit")
   

def port_range(port):
    """Check if the port is in the valid range."""
    if port < 0 or port > 65535:
        return "invalid"
    elif port <= 1023:
        return "system"
    elif port <= 49151:
        return "user"
    else:
        return "dynamic"


def check_port():
    port_input = int(input("Port: "))
    result = port_range(port_input)
    show_box(f"Port {port_input}: {result}")


def password_problem(password, username):
    """Check if the password is valid."""
    if len(password) < MIN_LENGTH:
        return "too short"
        
    elif password == username:
        return "same as the username"
        
    else:
        return ""

def check_password():
    """display the password check results."""
    username = input("Username: ")
    password = input("Password: ")
    result = password_problem(password, username)
    if result != "":
        show_box(f"Rejected: {result}")
    else:
        show_box("Password accepted")

def days_to_guess(digits, per_second):
    """Calculate the number of days to guess a PIN."""
    result = 10 ** digits // per_second // 86400
    return result


def check_pin():
    """Display the number of days to guess a PIN."""
    pin_gigits = int(input("PIN digits: "))
    guesses_per_second = int(input("Guesses per second: "))
    days = days_to_guess(pin_gigits, guesses_per_second)
    show_box(f"{pin_gigits} digits: {days} days")


show_menu()
number = 0

while True:
    choice = input("Choice (1, 2, 3, or q): ")
    
    if choice == '1':
        check_port()
        number += 1
    elif choice == '2':
        check_password()
        number += 1
    elif choice == '3':
        check_pin()
        number += 1
    elif choice == 'q':
        break
    else:
        show_box("Unknown choice")

show_box(f"Checks done: {number}")