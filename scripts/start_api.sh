#!/bin/bash

echo "🚀 Starting Sentinel Shield API..."

source venv/bin/activate

python -m sentinel_shield.api.server
