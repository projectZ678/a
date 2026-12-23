#!/usr/bin/env bash
# ---------------------------------------------------------------
#  Orkai C2 Server – startup panel
# ---------------------------------------------------------------
# When you SSH into the VPS, run this script to start the C2 server.
# It prints a simple panel, waits for you to press Enter, and then
# launches the Python server.  The Python script will prompt for the
# target IP, so there is no default IP in this shell script.
# ---------------------------------------------------------------
echo "=============================================="
echo "   Orkai C2 Server – Interactive Panel"
echo "=============================================="
echo "Press <Enter> to start the server..."
read -r

# Run the Python server
python3 src/c2_server.py

echo "Server started. Press Ctrl+C to stop."