# log_analyzer.py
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
    """Return the value after name= up the next space or end"""
    start = line.find(name + "=")
    if start == -1:
        return ""
    start += len(name) + 1
    end = line.find(" ", start)
    if end == -1:
        return line[start:]
    else:
        line[start:end]




def get_status(line):
    """Return the second word of the line (ok or faild)."""
    parts = line.split()
    return parts[1]




def count_status(status):
    """Counts how many lines have the given status."""
    count = 0
    for line in LOG.splitlines():
        if get_status(line) == status:
            count += 1
        return count



def show_summary():
    """Prints total lines Failed count and ok count."""
    print("Lines:", len(LOG.splitlines()))
    print("Failed:", count_status("Failed"))
    print("OK:", count_status("OK"))



def search(keyword):
    """Print lines matching keyword and total matches."""
    matches = 0
    line_nun = 1
    for line in LOG.splitlines():
        if keyword.lower() in line.lower():
            print(str(line_nun) + ":", line)
            matches += 1
        line_nun += 1
    print("Matches:", matches)



def ip_report(ip):
    """Prints failed logins for an ip and alerts if >= ALERT_LIMIT."""
    count = 0
    for line in LOG.splitlines():
        if get_status(line) == "FAILED" and get_field(line, "ip") == ip:
            parts = line.split()
            print(parts[0], get_field(line, "user"))
            count +=1
    print("Failed logins from " + ip + ":", count)
    if count >= ALERT_LIMIT:
        print("ALERT: possible password guessing.")



def mask(word):
    """Masks middle letters of word with * ."""
    if len(word) <= 2:
        return "*" * len(word)
    else:
        return word[0] + "*" * (len(word) - 2) + word[-1]

    


def show_masked():
    """Prints LOG with all usernames maske ."""
    for line in LOG.splitlines():
        user = get_field(line, "user")
        print(line.replace("user=" + user, "user=" + mask(user)))



def show_menu():
    """Prints the title and menu options."""
    print("AUTH LOG ANALYZER")
    print("1. Summary")
    print("2. Search")
    print("3. IP report")
    print("4. Masked log")
    print("q. Quit")



show_menu()
while True:
    choice = input("Choice: ").strip9.lower()
    if choice == "1":
        show_summary()
    elif choice == "2":
        keyword = input("keyword: ")
        search(keyword)
    elif choice == "3":
        ip = input("ip: ").strip()
        ip_report(ip)
    elif choice == "q":
        show_masked()
    elif choice == "q":
        print("Bye.")
        break
    else:
        print("Unknown choice.")





    