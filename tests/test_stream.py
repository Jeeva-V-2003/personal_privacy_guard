import pytest
from sentinel_shield.stream import StreamProcessor

def test_stream_processor_init():
    processor = StreamProcessor()
    assert processor.flow is not None

def test_suspicious_detection():
    processor = StreamProcessor()
    
    packet = {"dst_ip": "1.2.3.4", "connection_count": 150}
    assert processor._is_suspicious(packet) == True
    
    packet = {"dst_ip": "1.2.3.4", "total_bytes": 60 * 1024 * 1024}
    assert processor._is_suspicious(packet) == True
    
    packet = {"dst_ip": "1.2.3.4", "dst_port": 4444}
    assert processor._is_suspicious(packet) == True
    
    packet = {"dst_ip": "1.2.3.4", "connection_count": 5, "total_bytes": 1024}
    assert processor._is_suspicious(packet) == False
