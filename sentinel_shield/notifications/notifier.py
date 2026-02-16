import apprise
from typing import Dict, Any
import logging
from ..config import settings

logger = logging.getLogger(__name__)

class NotificationService:
    def __init__(self):
        self.apprise = apprise.Apprise()
        self._setup_channels()
    
    def _setup_channels(self):
        if settings.discord_webhook_url:
            self.apprise.add(settings.discord_webhook_url)
        
        if settings.telegram_bot_token and settings.telegram_chat_id:
            self.apprise.add(f"tgram://{settings.telegram_bot_token}/{settings.telegram_chat_id}")
        
        if settings.email_from and settings.email_to:
            self.apprise.add(
                f"mailto://{settings.email_from}:{settings.email_password}@{settings.email_smtp_server}:{settings.email_smtp_port}?to={settings.email_to}"
            )
    
    def send_alert(self, alert: Dict[str, Any]):
        packet = alert.get("packet", {})
        
        title = f"🚨 Sentinel Alert: {alert.get('risk_level', 'MEDIUM')} Risk"
        
        body = f"""Suspicious Activity Detected!

IP: {packet.get('dst_ip')}
Domain: {alert.get('domain') or 'Unknown'}
Port: {packet.get('dst_port', 'N/A')}
Data: {packet.get('total_bytes', 0) / (1024*1024):.2f} MB
Connections: {packet.get('connection_count', 0)}

Reason: {packet.get('reason', 'Unknown')}

AI Analysis:
{alert.get('ai_analysis', 'No analysis available')}
"""
        
        try:
            self.apprise.notify(title=title, body=body)
            logger.info(f"Alert sent for {packet.get('dst_ip')}")
        except Exception as e:
            logger.error(f"Failed to send notification: {e}")
