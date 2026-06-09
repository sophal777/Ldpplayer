import subprocess
import time

ADB = "adb"


def open_app(device, package):
    subprocess.run([
        ADB, "-s", device,
        "shell", "monkey",
        "-p", package,
        "-c", "android.intent.category.LAUNCHER",
        "1"
    ])
    time.sleep(5)


def close_app(device, package):
    subprocess.run([
        ADB, "-s", device,
        "shell", "am", "force-stop",
        package
    ])


def open_url(device, url):
    subprocess.run([
        ADB, "-s", device,
        "shell", "am", "start",
        "-a", "android.intent.action.VIEW",
        "-d", url
    ])
