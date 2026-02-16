import logging
import sys
import os
from bytewax.execution import run_main

from .capture import PacketSniffer
from .stream import StreamProcessor
from .analysis import AIAnalyzer
from .storage import VectorDatabase
from .notifications import NotificationService
from .config import settings

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class SentinelShield:
    def __init__(self):
        self.sniffer = PacketSniffer(
            interface=settings.network_interface,
            filter_rule=settings.capture_filter
        )
        self.processor = StreamProcessor()
        self.analyzer = AIAnalyzer(
            model=settings.ollama_model,
            host=settings.ollama_host
        )
        self.db = VectorDatabase(settings.lancedb_path)
        self.notifier = NotificationService()
        
        logger.info("Sentinel Shield initialized")
    
    def handle_alert(self, packet):
        """Process suspicious packet"""
        logger.warning(f"Suspicious activity: {packet.get('dst_ip')} - {packet.get('reason')}")
        
        alert = self.analyzer.analyze_traffic(packet)
        self.db.store_alert(alert)
        self.notifier.send_alert(alert)
        
        similar = self.db.search_similar_patterns(alert, limit=3)
        if similar:
            logger.info(f"Found {len(similar)} similar patterns in history")
    
    def start(self):
        """Start monitoring"""
        logger.info(f"Starting network monitoring on {settings.network_interface}")
        
        try:
            flow = self.processor.create_flow(
                self.sniffer.capture_packets(),
                self.handle_alert
            )
            
            run_main(flow)
            
        except KeyboardInterrupt:
            logger.info("Shutting down Sentinel Shield")
        except Exception as e:
            logger.error(f"Fatal error: {e}")
            sys.exit(1)

def main():
    if sys.platform != "win32" and os.geteuid() != 0:
        logger.error("This script requires root privileges. Run with sudo.")
        sys.exit(1)
    
    sentinel = SentinelShield()
    sentinel.start()

if __name__ == "__main__":
    main()
