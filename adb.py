import subprocess

ADB = "adb"


def run(cmd):
    return subprocess.run(
        [ADB] + cmd,
        capture_output=True,
        text=True
    )


def devices():
    result = run(["devices"])
    return [
        line.split("\t")[0]
        for line in result.stdout.splitlines()
        if "\tdevice" in line
    ]
