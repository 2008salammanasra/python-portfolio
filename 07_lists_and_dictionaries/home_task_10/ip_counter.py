#ip_count.py
#count IP addresses and finds the most frequent one.


def count_ips(ips):
    counts = {}
    for ip in ips:
        if ip in counts:
            counts[ip] += 1
        else:
            counts[ip] = 1
    return counts



def most_frequent(counts):
    top_ip = ""
    max_count = 0
    for ip in sorted(counts):
        if counts[ip] > max_count:
            top_ip = ip
            max_count = counts[ip]
    return (top_ip, max_count)



def main():
    line = input("IP addresses: ")
    ips = line.split()

    if len(ips) == 0:
        print("No addresses.")
        return

    counts = count_ips(ips)
    print("Total:", len(ips))
    print("Unique:", len(counts))

    for ip in sorted(counts):
        print(f"{ip}: {counts[ip]}")

    best_ip, best_count = most_frequent(counts)
    print(f"Most frequent: {best_ip} ({best_count})")


if __name__ == "__main__":
    main()