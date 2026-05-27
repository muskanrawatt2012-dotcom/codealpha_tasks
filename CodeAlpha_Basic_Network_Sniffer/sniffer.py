import sys
try:
    from scapy.all import sniff
except ImportError:
    sys.exit()
def process_network_packet(pkt):
    if pkt.haslayer("IP"):
        network_layer = pkt.getlayer("IP")
        print(f"Inbound/Outbound -> Src: {network_layer.src} | Dst: {network_layer.dst} | Proto: {network_layer.proto}")
if __name__ == "__main__":
    try:
        sniff(prn=process_network_packet, store=0)
    except KeyboardInterrupt:
        sys.exit()
