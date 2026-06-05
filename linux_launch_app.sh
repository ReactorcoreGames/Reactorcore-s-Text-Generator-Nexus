#!/bin/sh
if command -v python3 >/dev/null 2>&1; then
    python3 -m http.server 8000 &
elif command -v python >/dev/null 2>&1; then
    python -m http.server 8000 &
else
    echo "Python is not installed. Please install Python 3 and try again."
    exit 1
fi
sleep 1
if command -v xdg-open >/dev/null 2>&1; then
    xdg-open http://localhost:8000
elif command -v open >/dev/null 2>&1; then
    open http://localhost:8000
fi
wait
