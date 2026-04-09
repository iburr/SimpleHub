import time as t

hubports = [
    "Ethernet0/0",
    "Ethernet0/1",
    "Ethernet0/2",
    "Ethernet0/3",
    "Ethernet0/4"
]

boot_message = "\n++++ Hub is booting ++++\n"
print(boot_message)

print(hubports[0])
print(hubports[1])
print(hubports[2])
print(hubports[3])
print(hubports[4])

while True:
    port = input("Generating signal into port: \n")

    try: 
        port_num = int(port)
        if port_num < len(hubports) and port_num >= 0:
            print("\n----- Transmitting -----\n")
            t.sleep(3)
            ingress_port = hubports[port_num]
            print(f"\nReceiving signal on {ingress_port}\n")
            t.sleep(2)
        else:
            print(f"Invalid entry: {port}")
            print("Try again")
            continue


        for egress_port in hubports:
            if egress_port == ingress_port:
                print(f"Not transmitting on port {egress_port}")
            else:
                print(f"Transmitting on port {egress_port}")
    except ValueError:
        print("Please enter a valid Numeric value")

