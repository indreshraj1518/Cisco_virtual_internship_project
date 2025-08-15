from parser.config_parser import parse_config_file
from topology.builder import build_topology, visualize_topology, simulate_link_failure, export_topology_to_json
from simulator.simulate import start_simulation
from validator.checks import (
    find_duplicate_ips,
    find_mtu_mismatches,
    detect_loops
)
import random

def main():
    router_configs = {}

    # List of routers to process (add more as needed)
    routers = ["R1", "R2"]

    # Parse each router's config file
    for router in routers:
        path = f"config/{router}_config.txt"
        try:
            interfaces = parse_config_file(path)
            router_configs[router] = interfaces
        except FileNotFoundError:
            print(f"⚠️  Config file missing: {path}")
    
    # Build topology graph
    G = build_topology(router_configs)

    # Visualize topology
    visualize_topology(G)

    # Export topology as JSON
    export_topology_to_json(G)

    # ✅ Validate for duplicate IPs
    dups = find_duplicate_ips(router_configs)
    if dups:
        print("\n⚠️  Duplicate IPs found:")
        for ip, loc1, loc2 in dups:
            print(f" - IP {ip} used in both {loc1} and {loc2}")
    else:
        print("\n✅ No duplicate IPs found.")

    # ✅ Validate MTU mismatches
    mtu_issues = find_mtu_mismatches(router_configs)
    if mtu_issues:
        print("\n⚠️  MTU mismatches found in the same subnet:")
        for subnet, (iface1, mtu1), (iface2, mtu2) in mtu_issues:
            print(f" - Subnet {subnet}: {iface1} has MTU {mtu1}, {iface2} has MTU {mtu2}")
    else:
        print("\n✅ No MTU mismatches found.")

    # ✅ Detect network loops
    loops = detect_loops(G)
    if loops:
        print("\n🔁 Network loops detected:")
        for loop in loops:
            print(" → ".join(loop))
    else:
        print("\n✅ No network loops detected.")

    # ✅ Start multithreaded simulation
    print("\n🚀 Starting network simulation (10 seconds)...")
    start_simulation(router_configs, duration=10)
    
    # ✅ Simulate link failure after simulation
    if "links" in G.graph and G.graph["links"]:
        failing_link = random.choice(G.graph["links"])
        simulate_link_failure(G, failing_link)
    else:
        print("\n⚠️ No physical links found to simulate failure.")

if __name__ == "__main__":
    main()
