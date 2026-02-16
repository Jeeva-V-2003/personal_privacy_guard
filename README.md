# 🛡️ Sentinel Shield - Personal Network Intrusion & Privacy Guard

Real-time network monitoring system that uses local AI to detect suspicious traffic and protect your privacy.

## 🏗️ Architecture

```
Network Traffic → Scapy Sniffer → Bytewax Stream → AI Analysis (Ollama) → LanceDB → FastAPI → Notifications
```

## 🚀 Features

- Real-time packet capture and analysis
- Local LLM-powered threat classification (no cloud dependency)
- Vector-based pattern matching for recurring threats
- Multi-channel notifications (Discord, Telegram, Email)
- RESTful API for dashboard integration

## 📦 Installation

```bash
# Run installation script
chmod +x scripts/install.sh
./scripts/install.sh

# Or manual installation
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3.2:3b
```

## ⚙️ Configuration

```bash
cp .env.example .env
# Edit .env with your settings
```

## 🎯 Usage

```bash
# Start monitoring (requires sudo)
sudo ./scripts/start.sh

# Start API server (separate terminal)
./scripts/start_api.sh

# View dashboard
open http://localhost:8000/docs
```

## 📊 Project Structure

```
sentinel_shield/
├── capture/          # Network packet capture
├── stream/           # Real-time stream processing
├── analysis/         # AI-powered threat analysis
├── storage/          # Vector database layer
├── api/              # FastAPI endpoints
└── notifications/    # Alert delivery
```

## 🔒 Security Notes

- Requires root/admin privileges for packet capture
- All data processed locally (privacy-first)
- No telemetry or external data sharing

## 📈 Why This Project Stands Out

- **Edge Computing**: Solves privacy without cloud infrastructure
- **Local AI Integration**: Demonstrates LLM integration in data pipelines
- **Modern Tools**: Bytewax (streaming) over Airflow (batch)
- **Vector Search**: Advanced pattern matching with LanceDB
