Cisco Virtual Internship 2025 – Network Topology Generator & Simulator
📌 Overview
This project is a Python-based tool developed for the Cisco Virtual Internship 2025.
It automatically:

Parses router configuration files

Generates a hierarchical network topology

Validates configurations for errors

Simulates network activities

Injects faults to test resilience

The solution focuses on automation, optimization, and simulation of network operations.

📂 Folder Structure
bash
Copy
Edit
cisco_project/
│
├── config/ # Router configuration files (R1_config.txt, R2_config.txt, etc.)
│
├── parser/
│ └── config_parser.py # Reads and parses configuration files
│
├── topology/
│ └── builder.py # Builds and visualizes network topology
│
├── validator/
│ └── checks.py # Validation checks (duplicate IPs, MTU mismatches, loops, etc.)
│
├── simulator/
│ └── simulate.py # Multithreaded simulation of network devices
│
├── output/
│ ├── topology.png # Generated network topology diagram
│ └── topology.json # Topology data in JSON format
│
├── main.py # Main entry point
└── README.md # Project documentation
🛠 Features

1. Automatic Topology Generation
   Reads all router configs from config/

Builds topology using NetworkX

Exports diagram as topology.png

Saves structured data to topology.json

2. Configuration Validation
   Duplicate IP detection

MTU mismatch detection

Network loop detection

Extendable for VLAN label & gateway validation

3. Load Management
   Awareness of link capacity & traffic load

Recommendations for load balancing & path optimization

4. Simulation & Fault Injection
   Multithreaded router simulation

Day-1 operations: ARP, OSPF, neighbor discovery

Simulates link failures & reports affected nodes

Supports pause & resume for configuration changes

📥 Input Format
Each router configuration file follows this format:

kotlin
Copy
Edit
interface GigabitEthernet0/0
ip address 192.168.1.1
mtu 1500

interface GigabitEthernet0/1
ip address 10.0.0.1
mtu 1500
🚀 How to Run
Clone the repository

bash
Copy
Edit
git clone https://github.com/indreshraj1518/Cisco_virtual_internship_project
cd cisco_project
Install dependencies

bash
Copy
Edit
pip install networkx matplotlib
(Install scipy if using Kamada-Kawai layout)

Add configuration files
Place router configs in the config/ folder.

Run the project

bash
Copy
Edit
python main.py
📊 Output
output/topology.png – Visual network topology

output/topology.json – Structured JSON of network

Console Logs – Validation results, loop detection, simulation status, link failures

🔮 Future Enhancements
Real packet generation for simulation

Live traffic analysis & load balancing suggestions

VLAN optimization & protocol recommendation (BGP vs OSPF)

Integration with Cisco Packet Tracer for visual simulation
