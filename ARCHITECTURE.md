# Sentinel Shield Architecture

## System Overview

```
┌─────────────────┐
│  Network Layer  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Packet Capture  │  (Scapy)
│   - Raw packets │
│   - Metadata    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Stream Process  │  (Bytewax)
│   - Real-time   │
│   - Filtering   │
│   - Aggregation │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  AI Analysis    │  (Ollama + Llama 3.2)
│   - Local LLM   │
│   - Risk assess │
└────────┬────────┘
         │
         ├──────────────┐
         ▼              ▼
┌─────────────┐  ┌──────────────┐
│  Vector DB  │  │ Notification │
│  (LanceDB)  │  │  (Apprise)   │
└──────┬──────┘  └──────────────┘
       │
       ▼
┌─────────────┐
│  REST API   │  (FastAPI)
│  Dashboard  │
└─────────────┘
```

## Component Details

### 1. Packet Capture (capture/sniffer.py)
- Uses Scapy for raw packet capture
- Extracts IP, port, protocol metadata
- Requires root/admin privileges
- Yields packets as generator for streaming

### 2. Stream Processing (stream/processor.py)
- Bytewax dataflow for real-time processing
- Stateful aggregation (connection counts, bytes)
- Suspicious pattern detection
- Filters before AI analysis (reduces load)

### 3. AI Analysis (analysis/ai_analyzer.py)
- Local Ollama instance (privacy-first)
- Llama 3.2 3B model
- Reverse DNS lookup
- Risk classification (LOW/MEDIUM/HIGH/CRITICAL)

### 4. Vector Storage (storage/vector_db.py)
- LanceDB for time-series + vector search
- Pattern matching for recurring threats
- Historical analysis
- 384-dimensional embeddings

### 5. Notifications (notifications/notifier.py)
- Apprise for multi-channel alerts
- Discord, Telegram, Email support
- Formatted threat reports

### 6. REST API (api/server.py)
- FastAPI endpoints
- Recent alerts, search, statistics
- CORS enabled for web dashboards

## Data Flow

1. **Capture**: Raw packets → Metadata extraction
2. **Stream**: Metadata → Aggregation → Suspicious filtering
3. **Analyze**: Suspicious packets → AI classification
4. **Store**: Alerts → Vector DB (with embeddings)
5. **Notify**: High-risk alerts → Push notifications
6. **Query**: API → Historical data retrieval

## Security Considerations

- All processing is local (no cloud)
- Packet metadata only (no payload inspection)
- Root privileges isolated to capture module
- Environment-based secrets management

## Scalability

- Bytewax handles high-throughput streams
- LanceDB optimized for time-series queries
- Stateless API for horizontal scaling
- Async notification delivery
