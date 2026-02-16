import lancedb
import pyarrow as pa
from typing import Dict, Any, List
from datetime import datetime
import logging
import os

logger = logging.getLogger(__name__)

class VectorDatabase:
    def __init__(self, db_path: str = "./data/sentinel_db"):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.db = lancedb.connect(db_path)
        self._init_tables()
    
    def _init_tables(self):
        schema = pa.schema([
            pa.field("timestamp", pa.timestamp('us')),
            pa.field("src_ip", pa.string()),
            pa.field("dst_ip", pa.string()),
            pa.field("dst_port", pa.int32()),
            pa.field("protocol", pa.string()),
            pa.field("total_bytes", pa.int64()),
            pa.field("connection_count", pa.int32()),
            pa.field("domain", pa.string()),
            pa.field("reason", pa.string()),
            pa.field("ai_analysis", pa.string()),
            pa.field("risk_level", pa.string()),
            pa.field("vector", pa.list_(pa.float32(), 384))
        ])
        
        try:
            self.table = self.db.open_table("traffic_logs")
            logger.info("Opened existing traffic_logs table")
        except:
            self.table = self.db.create_table("traffic_logs", schema=schema)
            logger.info("Created new traffic_logs table")
    
    def store_alert(self, alert: Dict[str, Any]):
        packet = alert.get("packet", {})
        vector = self._create_embedding(packet, alert)
        
        record = {
            "timestamp": datetime.fromtimestamp(packet.get("timestamp", datetime.now().timestamp())),
            "src_ip": packet.get("src_ip", ""),
            "dst_ip": packet.get("dst_ip", ""),
            "dst_port": packet.get("dst_port", 0),
            "protocol": packet.get("transport", ""),
            "total_bytes": packet.get("total_bytes", 0),
            "connection_count": packet.get("connection_count", 0),
            "domain": alert.get("domain") or "",
            "reason": packet.get("reason", ""),
            "ai_analysis": alert.get("ai_analysis", ""),
            "risk_level": alert.get("risk_level", "MEDIUM"),
            "vector": vector
        }
        
        try:
            self.table.add([record])
            logger.info(f"Stored alert for {packet.get('dst_ip')}")
        except Exception as e:
            logger.error(f"Failed to store alert: {e}")
    
    def search_similar_patterns(self, alert: Dict[str, Any], limit: int = 5) -> List[Dict]:
        packet = alert.get("packet", {})
        query_vector = self._create_embedding(packet, alert)
        
        try:
            results = self.table.search(query_vector).limit(limit).to_list()
            return results
        except Exception as e:
            logger.error(f"Search failed: {e}")
            return []
    
    def get_recent_alerts(self, limit: int = 100) -> List[Dict]:
        try:
            return self.table.to_pandas().tail(limit).to_dict('records')
        except Exception as e:
            logger.error(f"Failed to fetch alerts: {e}")
            return []
    
    def _create_embedding(self, packet: Dict[str, Any], alert: Dict[str, Any]) -> List[float]:
        vector = [0.0] * 384
        vector[0] = float(packet.get("dst_port", 0)) / 65535.0
        vector[1] = float(packet.get("connection_count", 0)) / 1000.0
        vector[2] = float(packet.get("total_bytes", 0)) / (100 * 1024 * 1024)
        
        risk_map = {"LOW": 0.25, "MEDIUM": 0.5, "HIGH": 0.75, "CRITICAL": 1.0}
        vector[3] = risk_map.get(alert.get("risk_level", "MEDIUM"), 0.5)
        
        protocol_map = {"TCP": 0.33, "UDP": 0.66, "OTHER": 1.0}
        vector[4] = protocol_map.get(packet.get("transport", "OTHER"), 1.0)
        
        return vector
