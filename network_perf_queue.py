import time
import random
from collections import deque

# Priority Queueing Implementation with Retransmissions
class PriorityQueueing:
    def __init__(self, num_queues=3):
        self.queues = {i: deque() for i in range(num_queues)}
        self.num_queues = num_queues
        self.dropped_packets = []
        self.total_packets = 0

    def add_packet(self, packet, priority):
        """ Add packet to the appropriate priority queue """
        if priority >= self.num_queues:
            raise ValueError("Priority level exceeds available queues")
        self.queues[priority].append(packet)

    def process_queues(self):
        """ Process queues starting from highest priority """
        for priority in range(self.num_queues):
            if self.queues[priority]:
                packet = self.queues[priority].popleft()
                drop_chance = self.get_drop_probability(priority)
                if random.random() < drop_chance:
                    print(f"Packet {packet} from Priority {priority} dropped (Drop Chance: {drop_chance:.2f})")
                    self.dropped_packets.append(packet)
                    return False
                else:
                    print(f"Processed Packet {packet} from Priority {priority} queue")
                    self.total_packets += 1
                    return True
        return False

    def get_drop_probability(self, priority):
        """ Adjust drop probability dynamically based on priority and total packets """
        base_drop = 0.1 + (priority * 0.05)
        if self.total_packets > 10:
            return base_drop + 0.3  # Higher congestion
        elif self.total_packets > 5:
            return base_drop + 0.1  # Moderate congestion
        return base_drop

    def retransmit_dropped_packets(self):
        """ Attempt to retransmit dropped packets """
        print("\nRetransmitting Dropped Packets:")
        for packet in self.dropped_packets[:]:  # Iterate over a copy to allow modification
            print(f"Retransmitting {packet}")
            self.dropped_packets.remove(packet)

# Congestion Control Simulation
class CongestionControl:
    def __init__(self, max_window_size):
        self.window_size = 1
        self.max_window_size = max_window_size
        self.congestion_threshold = random.randint(6, 10)  # Dynamic threshold

    def slow_start(self):
        """ Slow Start phase """
        while self.window_size < self.congestion_threshold:
            self.window_size *= 2
            print(f"Slow Start: Window Size = {self.window_size}")
            time.sleep(0.5)

    def congestion_avoidance(self):
        """ Congestion Avoidance phase """
        while self.window_size < self.max_window_size:
            self.window_size += 1
            print(f"Congestion Avoidance: Window Size = {self.window_size}")
            time.sleep(0.5)

    def simulate_traffic(self):
        self.slow_start()
        self.congestion_avoidance()
        print("Congestion Control Simulation Completed.")

# Simulate network with randomness
def main():
    random.seed()  # Use system time for randomness
    print("\nPriority Queueing Example:")
    pq = PriorityQueueing(num_queues=3)
    
    # Add packets with random priorities
    packets = [f"Packet {i}" for i in range(1, 6)]
    random.shuffle(packets)
    for packet in packets:
        priority = random.randint(0, 2)
        pq.add_packet(packet, priority)

    for _ in range(10):
        if not pq.process_queues():
            time.sleep(1)
            pq.retransmit_dropped_packets()

    print("\nCongestion Control Simulation:")
    congestion_control = CongestionControl(max_window_size=16)
    congestion_control.simulate_traffic()

if __name__ == "__main__":
    main()
