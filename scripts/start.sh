#!/bin/bash

echo "🛡️  Starting Sentinel Shield..."

if [ "$EUID" -ne 0 ]; then 
    echo "Please run as root (sudo)"
    exit 1
fi

if ! pgrep -x "ollama" > /dev/null; then
    echo "Starting Ollama..."
    ollama serve &
    sleep 5
fi

if ! ollama list | grep -q "llama3.2:3b"; then
    echo "Pulling Llama 3.2 model..."
    ollama pull llama3.2:3b
fi

source venv/bin/activate

echo "Starting network monitoring..."
python -m sentinel_shield.main
