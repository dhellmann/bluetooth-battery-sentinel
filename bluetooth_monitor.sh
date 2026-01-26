#!/bin/bash

# Set your threshold
THRESHOLD=20

# Get the lowest battery percentage from connected devices
BATTERY_LEVEL=$(pmset -g accps | grep -oE '[0-9]+%' | tr -d '%' | sort -n | head -1)

if [ -z "$BATTERY_LEVEL" ]; then
    echo "No Bluetooth devices with battery reporting found."
    exit 0
fi

if [ "$BATTERY_LEVEL" -le "$THRESHOLD" ]; then
    osascript -e "display notification \"Bluetooth battery is at ${BATTERY_LEVEL}%\" with title \"Low Battery Warning\""
fi

echo "Current lowest battery: ${BATTERY_LEVEL}%"
