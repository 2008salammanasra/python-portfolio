#port_book.py
# Identifies network services by port number and tracks unknown ports.


SERVICES = {22: "ssh" , 25: "smtp", 53: "dns", 80: "http", 443: "https"}

def describe(port):
    return SERVICES.get(port, "unknown")


def main():
    known = []
    unknown = []

    while True:
        user_input = input("Port (or done): ")

        if user_input == "done":
            break

        if not user_input.isdigit():
            print("Not a number.")
            continue

        port = int(user_input)
        service = describe(port)
        print(f"{port}: {service}")

        if service == "unknown":
            unknown.append(port)
        else:
            known.append(port)

    print(f"Known: {len(known)}, Unknown: {len(unknown)}")
    print(f"Unknown ports: {sorted(unknown)}")


if __name__ == "__main__":
    main()

 

        