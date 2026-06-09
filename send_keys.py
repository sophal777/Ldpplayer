import subprocess

ADB = "adb"


def send_text(device, text):
    text = str(text).replace(" ", "%s")

    subprocess.run([
        ADB, "-s", device,
        "shell", "input", "text",
        text
    ])


def press_key(device, keycode):
    subprocess.run([
        ADB, "-s", device,
        "shell", "input", "keyevent",
        str(keycode)
    ])


def clear_text(device):
    # CTRL+A then DEL. Some Android fields may not support this fully.
    press_key(device, 113)  # CTRL_LEFT
    press_key(device, 29)   # A
    press_key(device, 67)   # DEL
