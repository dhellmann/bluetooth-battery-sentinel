#!/usr/bin/env python3

import argparse
import re
import subprocess


def get_device_battery_info():
    """Get battery info for all connected devices."""
    try:
        result = subprocess.run(
            ["pmset", "-g", "accps"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if result.returncode != 0:
            print("Error running pmset command")
            return []

        devices = []
        for line in result.stdout.strip().split("\n"):
            # Match device lines with battery percentage
            match = re.search(r"^\s*-(.+?)\s+\(id=\d+\)\s+(\d+)%", line)
            if match:
                device_name = match.group(1).strip()
                # Replace UTF-8 replacement character (often appears as black diamond with ?)
                device_name = device_name.replace("\ufffd", "'")
                battery_level = int(match.group(2))
                devices.append((device_name, battery_level))

        return devices
    except Exception as e:
        print(f"Error getting device info: {e}")
        return []


def send_notification(message, title="Low Battery Warning"):
    """Send a macOS notification."""
    try:
        script = f'display notification "{message}" with title "{title}"'
        subprocess.run(["osascript", "-e", script])
    except Exception as e:
        print(f"Error sending notification: {e}")


def main():
    parser = argparse.ArgumentParser(description="Monitor Bluetooth device battery levels")
    parser.add_argument(
        "-t", "--threshold", 
        type=int, 
        default=20, 
        help="Battery threshold percentage (default: 20%%)"
    )
    args = parser.parse_args()
    
    devices = get_device_battery_info()

    if not devices:
        print("No Bluetooth devices with battery reporting found.")
        return

    low_battery_devices = []

    print("Device battery levels:")
    for device_name, battery_level in devices:
        print(f"{device_name}: {battery_level}%")

        if battery_level <= args.threshold:
            low_battery_devices.append(f"{device_name}: {battery_level}%")

    # Send notification if any devices are below threshold
    if low_battery_devices:
        message = "\n".join(low_battery_devices)
        send_notification(message)


if __name__ == "__main__":
    main()
