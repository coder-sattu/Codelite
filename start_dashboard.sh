#!/bin/bash

echo "===================================="
echo "   AI Agent Dashboard Setup"
echo "===================================="
echo

# Check if Groq API key is set
if [ -z "$GROQ_API_KEY" ]; then
    echo "❌ ERROR: GROQ_API_KEY environment variable not set!"
    echo
    echo "Please set your Groq API key:"
    echo "  Linux/macOS: export GROQ_API_KEY=your_key_here"
    echo "  Windows: set GROQ_API_KEY=your_key_here"
    echo
    exit 1
fi

echo "✅ Groq API Key found"
echo

# Get script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "[1/3] Starting Dashboard Backend..."
cd dashboard/backend
python app.py &
BACKEND_PID=$!

echo "Backend started with PID: $BACKEND_PID"
sleep 3

echo "[2/3] Starting Dashboard Frontend..."
cd ../frontend
npm start &
FRONTEND_PID=$!

echo "Frontend started with PID: $FRONTEND_PID"
echo

echo "[3/3] Dashboard URLs:"
echo "   Frontend: http://192.168.1.121:3001"
echo "   Backend:  http://192.168.1.121:5001"
echo "   Health:   http://192.168.1.121:5001/health"
echo

echo "===================================="
echo "   AI Agent Dashboard Ready!"
echo "===================================="
echo
echo "Press Ctrl+C to stop all services"

# Wait for interrupt signal
trap 'echo "Stopping services..."; kill $BACKEND_PID $FRONTEND_PID; exit' INT
wait
