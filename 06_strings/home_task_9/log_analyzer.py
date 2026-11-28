#log_analyzer.py

ALERT_LIMIT = 3
LOG = """09:01 OK user=sara ip=192.0.2.5
09:02 FAILED user=admin ip=192.0.2.7
09:02 FAILED user=admin ip=192.0.2.7
09:03 FAILED user=root ip=192.0.2.7
09:04 OK user=omar ip=198.51.100.4
09:06 FAILED user=Sara ip=203.0.113.9
09:07 FAILED user=test ip=192.0.2.7
09:09 OK user=admin ip=192.0.2.5
09:12 FAILED user=guest ip=203.0.113.9
09:15 OK user=lina ip=198.51.100.8"""


def get_field(line, name):
    """Return the value after name=, or ""."""
    key = name + "="
    start = line.find(key)
    if start == -1:
        return ""
    start = start + len(key)
    end = line.find(" ", start)
    if end == -1:
        return line[start:]
    return line[start:end]


def get_status(line):
    """Return the second word of the line: OK or FAILED."""
    words = line.split()
    return words[1]


def count_status(status):
    """How many lines of LOG have this status."""
    count = 0
    for line in LOG.splitlines():
        if get_status(line) == status:
            count = count + 1
    return count


def show_summary():
    """Prints Lines:, Failed:, and OK:"""
    print(f"Lines: {len(LOG.splitlines())}")
    print(f"Failed: {count_status('FAILED')}")
    print(f"OK: {count_status('OK')}")


def search(keyword):
    number = 0
    matches = 0
    for line in LOG.splitlines():
        number = number + 1
        if keyword.lower() in line.lower():
            print(f"{number}: {line}")
            matches = matches + 1
    print(f"Matches: {matches}")

def ip_report(ip):
    """display the time and name of ip report"""
    total = 0
    ALERT = 3
    for line in LOG.splitline():
        if get_field(line, "ip") == ip and get_status(line) == "FAILE":
            total += 1
            lines = line.split()
            print (f"{lines[0]}   {get_field(line, "user")}")
        print (f"Failed logins from {total}: {ip}")
        if total >= ALERT:
            print ("ALERT: possible password guessing.")


def mask(word):
    """Return the word and hide some letters"""
    if len(word) <= 2:
        return "*" * len(word)
    return word[0] + "*" * (len(word) - 2) + word[-1]


def show_masked():
    """display all log and hide name by mask"""
    for line in LOG.splitlines():
        user = get_field(line, "user")
        print(line.replace(f"user={user}", f"user={mask(user)}"))


def show_menu():
    """display the menu"""
    print ("AUTH LOG ANALYZER")
    print ("1. Summary")
    print ("2. Search")
    print ("3. IP report")
    print ("4. Masked log")
    print ("q. Quit")


show_menu()
while True:
    choice = input("Choice: ").strip().lower()
    if choice == "1":
        show_summary()
    elif choice == "2":
        keyword = input("Keyword: ")
        search(keyword)
    elif choice == "3":
        ip = input("IP: ")
        ip_report(ip)
    elif choice == "4":
        show_masked()
    elif choice == "q":
        print("Bye.")
        break
    else:
        print("Unknown choice.")