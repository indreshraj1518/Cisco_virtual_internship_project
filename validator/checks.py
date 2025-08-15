import ipaddress
import networkx as nx

def find_duplicate_ips(router_configs):
    ip_map = {}
    duplicates = []

    for router, interfaces in router_configs.items():
        for iface in interfaces:
            ip = iface.get("ip")
            if ip:
                if ip in ip_map:
                    duplicates.append((ip, ip_map[ip], f"{router}:{iface['name']}"))
                else:
                    ip_map[ip] = f"{router}:{iface['name']}"
    
    return duplicates


def find_mtu_mismatches(router_configs):
    subnet_to_mtu = {}
    mismatches = []

    for router, interfaces in router_configs.items():
        for iface in interfaces:
            ip = iface.get("ip")
            mtu = iface.get("mtu")
            if ip and mtu:
                try:
                    net = ipaddress.IPv4Interface(f"{ip}/24").network  # Assuming /24
                    entry = (mtu, f"{router}:{iface['name']}")
                    if net not in subnet_to_mtu:
                        subnet_to_mtu[net] = [entry]
                    else:
                        for existing_mtu, existing_iface in subnet_to_mtu[net]:
                            if existing_mtu != mtu:
                                mismatches.append((
                                    str(net),
                                    (existing_iface, existing_mtu),
                                    (f"{router}:{iface['name']}", mtu)
                                ))
                        subnet_to_mtu[net].append(entry)
                except Exception as e:
                    print(f"❗ Invalid IP format: {ip} in {router}:{iface['name']}")

    return mismatches


def detect_loops(graph):
    try:
        # Convert to directed graph to check for logical cycles
        cycles = list(nx.simple_cycles(graph.to_directed()))
        return cycles
    except Exception as e:
        print("❗ Error during loop detection:", e)
        return []
