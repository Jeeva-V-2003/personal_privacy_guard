from scapy.all import sniff, IP, TCP, UDP
from typing import Generator, Dict, Any
import logging

logger = logging.getLogger(__name__)

class PacketSniffer:
    def __init__(self, interface: str = "eth0", filter_rule: str = "ip"):
        self.interface = interface
        self.filter_rule = filter_rule
        
    def capture_packets(self) -> Generator[Dict[str, Any], None, None]:
        logger.info(f"Starting packet capture on {self.interface}")
        
        def packet_handler(packet):
            if packet.haslayer(IP):
                metadata = {
                    "src_ip": packet[IP].src,
                    "dst_ip": packet[IP].dst,
                    "protocol": packet[IP].proto,
                    "size": len(packet),
                    "timestamp": packet.time
                }
                
                if packet.haslayer(TCP):
                    metadata["src_port"] = packet[TCP].sport
                    metadata["dst_port"] = packet[TCP].dport
                    metadata["transport"] = "TCP"
                elif packet.haslayer(UDP):
                    metadata["src_port"] = packet[UDP].sport
                    metadata["dst_port"] = packet[UDP].dport
                    metadata["transport"] = "UDP"
                else:
                    metadata["transport"] = "OTHER"
                
                return metadata
            return None
        
        try:
            for packet in sniff(iface=self.interface, filter=self.filter_rule, 
                              prn=packet_handler, store=False):
                result = packet_handler(packet)
                if result:
                    yield result
        except PermissionError:
            logger.error("Permission denied. Run with sudo/admin privileges.")
            raise
        except Exception as e:
            logger.error(f"Capture error: {e}")
            raise
