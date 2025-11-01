#!/bin/bash
# Startup script for Om Sai Fruit Backend

cd "$(dirname "$0")"

# Activate virtual environment if it exists
if [ -d "/tmp/.venv" ]; then
    source /tmp/.venv/bin/activate
fi

echo "Starting Om Sai Fruit Backend Server..."
echo "Admin credentials: fmkpildo@minimax.com / yLTfFmi8mE"
echo ""
echo "Backend will run on http://localhost:5000"
echo "Press Ctrl+C to stop the server"
echo ""

python3 app.py
