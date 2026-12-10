# ip_counter.py

def count_ips(ips):
    counts = {}
    for ip in ips:
        if ip in counts:
            counts[ip] = counts[ip] + 1
        else:
            counts[ip] = 1
    return counts


def most_frequent(counts):
    best_ip = None
    best_count = 0
    for ip in sorted(counts):
        if counts[ip] > best_count:
            best_ip = ip
            best_count = counts[ip]
    return (best_ip, best_count)

# Main
text = input("IP addresses: ")
ips = text.split()

if len(ips) == 0:
    print("No addresses")
else:
    counts = count_ips(ips)

    print("Total:", len(ips))
    print("Unique:", len(counts))
    for ip in sorted(counts):
        print(ip, counts[ip])

    ip, count = most_frequent(counts)
    print("Most frequent:", ip, count)