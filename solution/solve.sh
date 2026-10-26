#!/bin/sh
set -eu
cp /solution/reference_duplex.py /app/duplex.py
chmod 755 /app/duplex.py
mkdir -p /app/output
python3 /app/duplex.py /app/data/example.json /app/output/example_recovered.json
