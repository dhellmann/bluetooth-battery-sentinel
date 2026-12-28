# Bluetooth Battery Sentinel

Monitor battery levels of connected Bluetooth devices on macOS and send notifications when batteries are low.

## Usage

```bash
# Use default 20% threshold
python3 bluetooth_battery_sentinel.py

# Set custom threshold
python3 bluetooth_battery_sentinel.py -t 50
python3 bluetooth_battery_sentinel.py --threshold 30
```

## Requirements

- macOS with `pmset` command
- Python 3
- Connected Bluetooth devices with battery reporting

## Output

The script displays battery levels for all connected devices and sends a macOS notification for any device below the threshold.