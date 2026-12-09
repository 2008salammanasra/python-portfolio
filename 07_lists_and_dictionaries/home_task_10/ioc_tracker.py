#ioc_tracker.py
# Track indicators of compromise (IOCs) in a login log.

ALERT_LIMIT = 3

LOG = [("09:01", "OK", "sara", "192.0.2.5"),
("09:02", "FAILED", "admin", "192.0.2.7"),
("09:03", "FAILED", "root", "192.0.2.7"),
("09:04", "FAILED", "admin", "203.0.113.9"),
("09:05", "OK", "omar", "198.51.100.4"),
("09:06", "FAILED", "admin", "192.0.2.7"),
("09:07", "FAILED", "sara", "198.51.100.4"),
("09:08", "OK", "lina", "192.0.2.5"),
("09:09", "FAILED", "root", "203.0.113.9"),
("09:10", "FAILED", "guest", "192.0.2.7"),
]

BLOCKLIST = {"203.0.113.9", "198.51.100.66"}
watchlist = set()

def failed_events():
    failed =[]
    for entry in LOG:
        if entry[1] == "FAILED":
            failed.append(entry)
    return failed


def count_by_ip(events):
    counts = {}
    for entry in events:
        ip = entry[3]
        counts[ip] = counts.get(ip, 0) + 1
    return counts


def users_of(events):
    users = set()
    for entry in events:
        users.add(entry[2])
    return users

def group_by_user(events):
    grouped = {}
    for entry in events:
        user = entry[2]
        ip = entry[3]
        if user not in grouped:
            grouped[user] = []
        grouped[use].append(ip)
    return grouped

def top_ip(counts):
    best_ip = None
    best_count = -1
    for ip in sorted(counts):
        if counts[ip] > best_count:
            best_ip = ip
            best_count = counts[ip]
    return (best_ip, best_count)



def show_summary():
    failed = failed_events()
    all_ips = count_by_ip(LOG)
    failed_users = users_of(failed)
    print(f"Events: {len(LOG)}")
    print(f"Failed: {len(failed)}")
    print(f"Unique IPs: {len(all_ips)}")
    print(f"Users with failures: {', '.join(sorted(failed_users))}")


def show_counts():
    failed = failed_events()
    counts = count_by_ip(failed)
    for ip in sorted(counts):
        if counts[ip] >= ALERT_LIMIT:
            alert_tag = " ALERT"
        else:
            alert_tag = ""
        print(f"{ip}: {counts[ip]:{alert_tag}}")
    winner_ip, winner_count = top_ip(counts)
    print(f"Top: {winner_ip} ({winner_count})")




def show_user(user):
    user_clean = user.strip().lower()
    failed = failed_events()
    grouped = group_by_user(failed)
    if user_clean not in grouped:
        print(f"No failures for {user_clean}.")
    else:
        ips = grouped[user_clean]
        unique_ips = sorted(set(ips))
        print(f"{user_clean}: {len(ips)} failures from {','.join(unique_ips)}")


def show_blocked():
    all_ips = set(count_by_ip(LOG).keys())
    seen_blocked = sorted(all_ips & BLOCKLIST)
    print(f"Block-listed IPs seen: {','.join(seen_blocked)}")


def watch(ip):
    ip_clean = ip.strip()
    if ip_clean in watchlist:
        print("Already watched.")
    else:
        watchlist.add(ip_clean)
        all_counts = count_by_ip(LOG)
        seen_count =  all_counts.get(ip_clean, 0)
        print(f"Watching {ip_clean}: {seen_count} events")
    print(f"Watchlist: {','.join(sorted(watchlist))}")



def show_menu():
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")


   
def main():
        show_menu()
        while True:
            choice = input("Choice: ").strip().lower()
            if choice == "1":
                show_summary()
            elif choice == "2":
                show_counts()
            elif choice =="3":
                user = input("user: ")
                show_user()
            elif choice == "4":
                show_blocked
            elif choice == "5":
                ip = input("ip: ")
            elif choice =="q":
                print("Bye.")
                break
            else:
                print("Unknown choice.")


if __name__ == "__main__":
    main()

    