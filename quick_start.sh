#!/bin/bash

# PhantomNet C2 - Quick Start Script
# This script provides a quick way to start the C2 server

echo "👻 PhantomNet C2 - Quick Start"
echo "================================"

# Check if running as root
if [ "$EUID" -ne 0 ]; then
    echo "❌ This script must be run as root (use sudo)"
    exit 1
fi

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check if Python 3 is installed
if ! command_exists python3; then
    echo "❌ Python 3 is not installed. Please install it first."
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "phantom_env" ]; then
    echo "📦 Creating Python virtual environment..."
    python3 -m venv phantom_env
fi

# Activate virtual environment and install dependencies
echo "📦 Installing dependencies..."
source phantom_env/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# Generate SSL certificates if they don't exist
if [ ! -f "ssl/cert.pem" ] || [ ! -f "ssl/key.pem" ]; then
    echo "🔐 Generating SSL certificates..."
    mkdir -p ssl
    openssl req -x509 -newkey rsa:4096 -keyout ssl/key.pem -out ssl/cert.pem -days 365 -nodes -subj '/CN=localhost'
fi

# Check if DuckDNS token is configured
if [ ! -f "duckdns_token.txt" ]; then
    echo "⚠️  Warning: DuckDNS token not found!"
    echo "   Create duckdns_token.txt with your DuckDNS token to enable automatic DNS updates"
    echo "   Get your token from: https://www.duckdns.org/"
fi

# Start the C2 server
echo "🚀 Starting PhantomNet C2 server..."
echo "   C2 Server: https://localhost:8443"
echo "   Admin Panel: http://localhost:5000"
echo "   Default Admin: admin / phantom_admin_2024"
echo ""
echo "Press Ctrl+C to stop the server"
echo "================================"

# Start the server
python3 phantom_c2_server.py
