import re

def parse_config_file(filepath):
    with open(filepath, 'r') as f:
        lines = f.readlines()

    interfaces = []
    current_iface = None

    for line in lines:
        line = line.strip()
        if line.startswith("interface"):
            if current_iface:
                interfaces.append(current_iface)
            current_iface = {"name": line.split()[1], "ip": None, "mtu": None}
        elif line.startswith("ip address") and current_iface:
            ip_parts = line.split()
            current_iface["ip"] = ip_parts[2]
        elif line.startswith("mtu") and current_iface:
            current_iface["mtu"] = line.split()[1]

    if current_iface:
        interfaces.append(current_iface)

    return interfaces
