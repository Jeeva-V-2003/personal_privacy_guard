import ollama
import socket
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)

class AIAnalyzer:
    def __init__(self, model: str = "llama3.2:3b", host: str = "http://localhost:11434"):
        self.model = model
        self.host = host
        
    def analyze_traffic(self, packet: Dict[str, Any]) -> Dict[str, Any]:
        dst_ip = packet.get("dst_ip")
        dst_port = packet.get("dst_port", "unknown")
        reason = packet.get("reason", "Unknown")
        
        domain = self._reverse_dns(dst_ip)
        prompt = self._build_prompt(dst_ip, domain, dst_port, reason, packet)
        
        try:
            response = ollama.generate(model=self.model, prompt=prompt, options={"temperature": 0.3})
            analysis = response.get("response", "Unable to analyze")
            
            return {
                "packet": packet,
                "domain": domain,
                "ai_analysis": analysis,
                "risk_level": self._extract_risk_level(analysis)
            }
        except Exception as e:
            logger.error(f"AI analysis failed: {e}")
            return {
                "packet": packet,
                "domain": domain,
                "ai_analysis": f"Analysis unavailable: {str(e)}",
                "risk_level": "MEDIUM"
            }
    
    def _reverse_dns(self, ip: str) -> Optional[str]:
        try:
            return socket.gethostbyaddr(ip)[0]
        except:
            return None
    
    def _build_prompt(self, ip: str, domain: Optional[str], port: Any, reason: str, packet: Dict[str, Any]) -> str:
        domain_info = f"Domain: {domain}" if domain else "Domain: Unknown"
        
        return f"""Analyze this network connection for security risks:

IP Address: {ip}
{domain_info}
Port: {port}
Protocol: {packet.get('transport', 'unknown')}
Reason Flagged: {reason}
Data Transferred: {packet.get('total_bytes', 0)} bytes
Connection Count: {packet.get('connection_count', 0)}

Provide a brief security assessment (2-3 sentences):
1. Is this likely malicious, telemetry, or legitimate traffic?
2. What type of service/application might this be?
3. Risk level: LOW, MEDIUM, HIGH, or CRITICAL

Keep response concise and actionable."""
    
    def _extract_risk_level(self, analysis: str) -> str:
        analysis_lower = analysis.lower()
        
        if "critical" in analysis_lower:
            return "CRITICAL"
        elif "high" in analysis_lower:
            return "HIGH"
        elif "medium" in analysis_lower:
            return "MEDIUM"
        else:
            return "LOW"
