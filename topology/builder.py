import networkx as nx
import matplotlib.pyplot as plt
import ipaddress
import json
import os

# 🛠 Build the network topology from parsed router configs
def build_topology(router_configs):
    G = nx.Graph()
    ip_to_iface = {}

    for router_name, interfaces in router_configs.items():
        G.add_node(router_name, type='router')

        for iface in interfaces:
            iface_node = f"{router_name}:{iface['name']}"
            G.add_node(iface_node, ip=iface['ip'], mtu=iface['mtu'], type='interface')
            G.add_edge(router_name, iface_node)

            # Group interfaces by subnet
            if iface['ip']:
                try:
                    ip_obj = ipaddress.IPv4Interface(f"{iface['ip']}/24")
                    network = ip_obj.network
                    ip_to_iface.setdefault(network, []).append(iface_node)
                except Exception as e:
                    print(f"❗ Invalid IP format: {iface['ip']}")

    # Link interfaces in the same subnet
    for iface_list in ip_to_iface.values():
        for i in range(len(iface_list)):
            for j in range(i + 1, len(iface_list)):
                u, v = iface_list[i], iface_list[j]
                G.add_edge(u, v)
                G[u][v]["type"] = "link"

    # Store list of physical links for simulations or failures
    G.graph["links"] = [
        (u, v) for u, v in G.edges()
        if G[u][v].get("type") == "link"
    ]

    return G

# 📊 Visualize the topology graph
def visualize_topology(G):
    pos = nx.kamada_kawai_layout(G)  # Better layout
    plt.figure(figsize=(14, 10))

    nx.draw(G, pos, with_labels=False, node_size=2000, node_color='lightblue')
    labels = {node: node for node in G.nodes}
    nx.draw_networkx_labels(G, pos, labels, font_size=7)

    plt.title("Cisco Virtual Internship - Network Topology")
    plt.tight_layout()
    plt.savefig("output/topology.png")  # Save as image file
    plt.show()

# 💣 Simulate a link failure
def simulate_link_failure(G, link):
    if link in G.edges():
        print(f"\n💥 Simulating link failure: {link[0]} ⟷ {link[1]}")
        G.remove_edge(*link)

        components = list(nx.connected_components(G))
        if len(components) > 1:
            print(f"🚨 Network is now split into {len(components)} parts!")
            for i, comp in enumerate(components, 1):
                print(f"  - Component {i}: {comp}")
        else:
            print("✅ Network is still fully connected.")
    else:
        print("❗ Link does not exist or was already removed.")

# 📤 Export the topology as a JSON file
def export_topology_to_json(G, filename="output/topology.json"):
    data = {
        "nodes": [],
        "links": []
    }

    for node, attrs in G.nodes(data=True):
        data["nodes"].append({
            "id": node,
            "type": attrs.get("type", "unknown"),
            "ip": attrs.get("ip", ""),
            "mtu": attrs.get("mtu", "")
        })

    for u, v, attrs in G.edges(data=True):
        data["links"].append({
            "source": u,
            "target": v,
            "type": attrs.get("type", "unknown")
        })

    os.makedirs(os.path.dirname(filename), exist_ok=True)

    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

    print(f"\n📝 Topology exported to {filename}")
