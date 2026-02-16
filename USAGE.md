# Sentinel Shield Usage Guide

## Quick Start

### 1. Installation

```bash
# Run installation script
chmod +x scripts/install.sh
./scripts/install.sh

# Or manual installation
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Configuration

```bash
# Copy environment template
cp .env.example .env

# Edit configuration
nano .env
```

Key settings:
- `NETWORK_INTERFACE`: Your network interface (eth0, wlan0, etc.)
- `OLLAMA_MODEL`: AI model to use (default: llama3.2:3b)
- Notification channels (Discord, Telegram, Email)

### 3. Start Monitoring

```bash
# Start main monitor (requires sudo)
sudo ./scripts/start.sh

# In another terminal, start API
./scripts/start_api.sh
```

## Usage Examples

### Monitor Specific Interface

```bash
# Edit .env
NETWORK_INTERFACE=wlan0

# Start monitoring
sudo python -m sentinel_shield.main
```

### View Dashboard

```bash
# Open browser
http://localhost:8000/docs

# Get recent alerts
curl http://localhost:8000/alerts/recent

# Search by IP
curl http://localhost:8000/alerts/search?ip=192.168.1.100

# Get statistics
curl http://localhost:8000/stats
```

### Configure Notifications

#### Discord
```bash
# .env
DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/YOUR_WEBHOOK
```

#### Telegram
```bash
# .env
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id
```

#### Email
```bash
# .env
EMAIL_SMTP_SERVER=smtp.gmail.com
EMAIL_FROM=your@email.com
EMAIL_TO=alert@email.com
EMAIL_PASSWORD=your_app_password
```

## Docker Deployment

```bash
# Build and start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

## Troubleshooting

### Permission Denied
```bash
# Run with sudo
sudo python -m sentinel_shield.main
```

### Ollama Not Found
```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Pull model
ollama pull llama3.2:3b
```

### No Packets Captured
```bash
# Check interface name
ip link show

# Update .env with correct interface
NETWORK_INTERFACE=your_interface
```

### High CPU Usage
```bash
# Use smaller model
OLLAMA_MODEL=llama3.2:1b

# Increase alert threshold
SUSPICIOUS_PACKET_THRESHOLD=200
```

## Advanced Usage

### Custom Blocklists

Edit `config/blocklists.json`:
```json
{
  "suspicious_domains": ["tracking.example.com"],
  "suspicious_ips": ["192.0.2.0/24"],
  "high_risk_ports": [4444, 5555]
}
```

### API Integration

```python
import requests

# Get alerts
response = requests.get("http://localhost:8000/alerts/recent")
alerts = response.json()

# Search high-risk alerts
response = requests.get("http://localhost:8000/alerts/search?risk_level=HIGH")
```

### Programmatic Usage

```python
from sentinel_shield import SentinelShield

sentinel = SentinelShield()
sentinel.start()
```
