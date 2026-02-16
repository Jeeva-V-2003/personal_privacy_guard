from bytewax.dataflow import Dataflow
from bytewax.inputs import PartitionedInput, StatelessSource
from bytewax.outputs import StatelessSink, PartitionedOutput
from typing import Dict, Any
from collections import defaultdict
import logging

logger = logging.getLogger(__name__)

class PacketSource(StatelessSource):
    def __init__(self, packet_generator):
        self.packet_generator = packet_generator
    
    def next(self):
        return next(self.packet_generator)

class PacketInput(PartitionedInput):
    def __init__(self, packet_generator):
        self.packet_generator = packet_generator
    
    def list_parts(self):
        return ["single"]
    
    def build_part(self, for_part, resume_state):
        return PacketSource(self.packet_generator)

class AlertSink(StatelessSink):
    def __init__(self, callback):
        self.callback = callback
    
    def write(self, item):
        self.callback(item)

class AlertOutput(PartitionedOutput):
    def __init__(self, callback):
        self.callback = callback
    
    def list_parts(self):
        return ["single"]
    
    def build_part(self, for_part, resume_state):
        return AlertSink(self.callback)

class StreamProcessor:
    def __init__(self):
        self.flow = Dataflow("network_monitor")
        self.traffic_stats = defaultdict(lambda: {"count": 0, "total_bytes": 0})
    
    def create_flow(self, packet_generator, alert_callback):
        stream = self.flow.input("packets", PacketInput(packet_generator))
        stream = self.flow.map("extract_features", stream, self._extract_features)
        stream = self.flow.filter("filter_suspicious", stream, self._is_suspicious)
        self.flow.output("alerts", stream, AlertOutput(alert_callback))
        return self.flow
    
    def _extract_features(self, packet: Dict[str, Any]) -> Dict[str, Any]:
        dst_ip = packet.get("dst_ip")
        self.traffic_stats[dst_ip]["count"] += 1
        self.traffic_stats[dst_ip]["total_bytes"] += packet.get("size", 0)
        packet["connection_count"] = self.traffic_stats[dst_ip]["count"]
        packet["total_bytes"] = self.traffic_stats[dst_ip]["total_bytes"]
        return packet
    
    def _is_suspicious(self, packet: Dict[str, Any]) -> bool:
        if packet.get("connection_count", 0) > 100:
            packet["reason"] = "High frequency connections"
            return True
        if packet.get("total_bytes", 0) > 50 * 1024 * 1024:
            packet["reason"] = "Large data transfer"
            return True
        suspicious_ports = [4444, 5555, 6666, 31337]
        if packet.get("dst_port") in suspicious_ports:
            packet["reason"] = f"Suspicious port: {packet.get('dst_port')}"
            return True
        return False
