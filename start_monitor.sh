#!/bin/bash
# SecureNet-Monitor Startup Script
# This script activates the virtual environment and starts the network security monitor

cd "$(dirname "$0")"

# Activate virtual environment
source venv/bin/activate

# Start the application with sudo (required for packet capture)
echo "Starting SecureNet-Monitor..."
echo "You will need to enter your password for packet capture capabilities."
echo ""
echo "Once started, access the dashboard at: http://localhost:5001"
echo ""
sudo python app.py
