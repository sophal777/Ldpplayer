import re
import subprocess
import xml.etree.ElementTree as ET

ADB = "adb"


def click_text(device, text):
    subprocess.run([
        ADB, "-s", device,
        "shell", "uiautomator", "dump",
        "/sdcard/window_dump.xml"
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    subprocess.run([
        ADB, "-s", device,
        "pull",
        "/sdcard/window_dump.xml",
        "window_dump.xml"
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    tree = ET.parse("window_dump.xml")
    root = tree.getroot()

    for node in root.iter("node"):
        if node.attrib.get("text", "") == text:
            bounds = node.attrib.get("bounds", "")
            nums = list(map(int, re.findall(r"\d+", bounds)))

            if len(nums) == 4:
                x = (nums[0] + nums[2]) // 2
                y = (nums[1] + nums[3]) // 2

                subprocess.run([
                    ADB, "-s", device,
                    "shell", "input", "tap",
                    str(x), str(y)
                ])
                return True

    return False


def click_text_retry(device, text, retry=10, delay=1):
    import time
    for _ in range(retry):
        if click_text(device, text):
            return True
        time.sleep(delay)
    return False
