import threading
import time
import random

# Each router will run in its own thread
class RouterThread(threading.Thread):
    def __init__(self, name, interfaces):
        super().__init__()
        self.name = name
        self.interfaces = interfaces
        self.running = True

    def run(self):
        print(f"🔌 [START] {self.name} is up with {len(self.interfaces)} interfaces")
        while self.running:
            iface = random.choice(self.interfaces)
            print(f"📡 {self.name} sends ARP from {iface['name']} ({iface['ip']})")
            time.sleep(random.uniform(1.0, 2.0))

    def stop(self):
        self.running = False


# 🔽 Add THIS function in the same file, BELOW RouterThread class
def start_simulation(router_configs, duration=10):
    threads = []

    for router, interfaces in router_configs.items():
        t = RouterThread(router, interfaces)
        threads.append(t)
        t.start()

    time.sleep(duration)

    # Stop all routers
    for t in threads:
        t.stop()

    # Wait for all threads to finish
    for t in threads:
        t.join()

    print("\n✅ Simulation ended.")
