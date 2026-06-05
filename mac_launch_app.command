#!/bin/sh
cd "$(dirname "$0")"
if command -v python3 >/dev/null 2>&1; then
    python3 -m http.server 8000 &
elif command -v python >/dev/null 2>&1; then
    python -m http.server 8000 &
else
    echo "Python is not installed. Please install Python 3 from python.org and try again."
    read -p "Press enter to close..."
    exit 1
fi
sleep 1
open http://localhost:8000
wait
