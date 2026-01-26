# Bluetooth Monitor

Monitor battery levels of connected Bluetooth devices on macOS and send notifications when batteries are low.

## Usage

```bash
python3 bluetooth_monitor.py
```

Set the battery threshold by modifying the `THRESHOLD` variable (default: 20%).

## Requirements

- macOS with `pmset` command
- Python 3
- Connected Bluetooth devices with battery reporting

## Output

The script displays battery levels for all connected devices and sends a macOS notification for any device below the threshold.