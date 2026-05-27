import sys
try:
    from scapy.all import sniff, ICMP, IP
except ImportError:
    sys.exit()
traffic_ledger = {}
def analyze_incoming_traffic(packet_data):
    if packet_data.haslayer(ICMP) and packet_data.haslayer(IP):
        origin_ip = packet_data[IP].src
        traffic_ledger[origin_ip] = traffic_ledger.get(origin_ip, 0) + 1
        print(f"Packet from {origin_ip} | Cumulative count: {traffic_ledger[origin_ip]}")
        if traffic_ledger[origin_ip] > 5:
            print(f"[ALERT] Intrusion Detected! ICMP Flood from IP: {origin_ip} (Packets: {traffic_ledger[origin_ip]})")
if __name__ == "__main__":
    print("IDS loopback defense monitoring started...")
    try:
        sniff(iface="lo", filter="icmp", prn=analyze_incoming_traffic, store=0)
    except KeyboardInterrupt:
        sys.exit()
