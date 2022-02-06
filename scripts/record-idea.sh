#!/bin/sh
# Echoes a generated idea so I can append it to the logbook manually.
if [ -z "$1" ]; then
  echo "Usage: $0 <seed>"
  exit 1
fi
python -m spectrumforge.cli --seed "$1"
