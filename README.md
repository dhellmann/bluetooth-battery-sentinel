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

## Example launchd configuration

The file `bluetooth-battery-sentinel.plist` is an example launchd configuration.
Because launchd does not reliably resolve relative paths, update its
`ProgramArguments` to use absolute paths:

```xml
<key>ProgramArguments</key>
<array>
    <string>/usr/bin/python3</string>
    <string>/FULL/PATH/TO/bluetooth_battery_sentinel.py</string>
</array>
```

Replace `/FULL/PATH/TO` with the output of `realpath bluetooth_battery_sentinel.py`.

The service runs immediately and every hour. Install it for the current macOS
user with:

```bash
cd /FULL/PATH/TO/bluetooth-battery-sentinel

# Verify the script and plist.
chmod 755 bluetooth_battery_sentinel.py
plutil -lint bluetooth-battery-sentinel.plist

# Copy it into the per-user launchd directory.
mkdir -p "$HOME/Library/LaunchAgents"
cp bluetooth-battery-sentinel.plist \
  "$HOME/Library/LaunchAgents/bluetooth-battery-sentinel.plist"
plutil -lint "$HOME/Library/LaunchAgents/bluetooth-battery-sentinel.plist"

# Load it for the current macOS user.
launchctl bootstrap "gui/$(id -u)" \
  "$HOME/Library/LaunchAgents/bluetooth-battery-sentinel.plist"
```

Check the loaded service with:

```bash
launchctl print "gui/$(id -u)/bluetooth-battery-sentinel"
```

To update and reload it:

```bash
launchctl bootout "gui/$(id -u)" \
  "$HOME/Library/LaunchAgents/bluetooth-battery-sentinel.plist"

cp bluetooth-battery-sentinel.plist \
  "$HOME/Library/LaunchAgents/bluetooth-battery-sentinel.plist"

launchctl bootstrap "gui/$(id -u)" \
  "$HOME/Library/LaunchAgents/bluetooth-battery-sentinel.plist"
```

To remove it:

```bash
launchctl bootout "gui/$(id -u)" \
  "$HOME/Library/LaunchAgents/bluetooth-battery-sentinel.plist"

rm "$HOME/Library/LaunchAgents/bluetooth-battery-sentinel.plist"
```

Optional: add `StandardOutPath` and `StandardErrorPath` keys to the plist for
debugging. User launch agents run only while that macOS user is logged in, and
notification permissions may need to be granted to the relevant terminal or
script process.
