import subprocess
import time

ADB = r"C:\platform-tools\adb.exe"


# ---------------- RUN ADB ----------------
def run_adb(cmd):
    try:
        result = subprocess.check_output(
            [ADB] + cmd,
            encoding="utf-8",
            timeout=10
        )
        return result
    except Exception as e:
        print("ADB Error:", e)
        return ""


# ---------------- GET DEVICES ----------------
def adb_devices():
    output = run_adb(["devices"])

    if not output:
        return []

    devices = []
    lines = output.strip().split("\n")[1:]

    for line in lines:
        if "\tdevice" in line:
            devices.append(line.split("\t")[0])

    return devices


# ---------------- TAP ----------------
def tap(device, x, y):
    run_adb([
        "-s", device,
        "shell", "input", "tap",
        str(x), str(y)
    ])


# ---------------- TEXT ----------------
def text(device, value):
    value = str(value).replace(" ", "%s")

    run_adb([
        "-s", device,
        "shell", "input", "text",
        value
    ])


# ---------------- BACK ----------------
def back(device):
    run_adb([
        "-s", device,
        "shell", "input", "keyevent", "4"
    ])


# ---------------- HOME ----------------
def home(device):
    run_adb([
        "-s", device,
        "shell", "input", "keyevent", "3"
    ])


# ---------------- ENTER ----------------
def enter(device):
    run_adb([
        "-s", device,
        "shell", "input", "keyevent", "66"
    ])


# ---------------- OPEN APP ----------------
def open_app(device, package):
    run_adb([
        "-s", device,
        "shell",
        "monkey",
        "-p", package,
        "-c",
        "android.intent.category.LAUNCHER",
        "1"
    ])


# ---------------- CLOSE APP ----------------
def close_app(device, package):
    run_adb([
        "-s", device,
        "shell",
        "am",
        "force-stop",
        package
    ])


# ---------------- SWIPE ----------------
def swipe(device, x1, y1, x2, y2, speed=300):
    run_adb([
        "-s", device,
        "shell", "input", "swipe",
        str(x1), str(y1),
        str(x2), str(y2),
        str(speed)
    ])


# ---------------- SCREENSHOT ----------------
def screenshot(device, file="screen.png"):
    subprocess.run([
        ADB,
        "-s", device,
        "exec-out",
        "screencap", "-p"
    ], stdout=open(file, "wb"))
