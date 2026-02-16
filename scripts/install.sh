#!/bin/bash

echo "📦 Installing Sentinel Shield..."

python3 -m venv venv
source venv/bin/activate

pip install --upgrade pip
pip install -r requirements.txt

if ! command -v ollama &> /dev/null; then
    echo "Installing Ollama..."
    curl -fsSL https://ollama.com/install.sh | sh
fi

if [ ! -f .env ]; then
    cp .env.example .env
    echo "Created .env file. Please configure it."
fi

chmod +x scripts/*.sh

echo "✅ Installation complete!"
echo "Configure .env file and run: sudo ./scripts/start.sh"
