#port_book.py

SERVICES = {22: "ssh", 25: "smtp", 53: "dns", 80: "http", 443: "https"}

def describe_port(port):
    """Returns the service name, or unknown."""
    return SERVICES.get(port, "unknown")


# Main
known = []
unknown = []

while True:
    text = input("Port (or done): ")

    if text == "done":
        break

    if not text.isdigit():
        print("Not a number.")
        continue

    port = int(text)
    name = describe_port(port)
    print(f"{port}: {name}")

    if name == "unknown":
        unknown.append(port)
    else:
        known.append(port)

print(f"Known: {len(known)}, Unknown: {len(unknown)}")
print(f"Unknown ports: {sorted(unknown)}")
    