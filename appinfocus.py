#!/usr/bin/env python3

# adapted from https://medium.com/macoclock/mac-window-focus-bug-dc5211ce570c

from AppKit import NSWorkspace
import time


def win_focus():
    while True:
        # Ask NSWorkspace for the *current* active app each time
        active_app_info = NSWorkspace.sharedWorkspace().activeApplication()
        active_app_name = active_app_info.get("NSApplicationName", "Unknown")

        print(f"App In Focus: {active_app_name}")
        time.sleep(3)


if __name__ == "__main__":
    try:
        win_focus()
    except KeyboardInterrupt:
        print("\nStopped.")
