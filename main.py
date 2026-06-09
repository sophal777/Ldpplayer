import time

from adb import devices
from app import open_app, close_app
from click_text import click_text_retry
from send_keys import send_text
from random_all import random_name, random_password, random_phone

PACKAGE = "com.facebook.katana"


def main():
    all_devices = devices()

    if not all_devices:
        print("No device found")
        return

    device = all_devices[0]
    print("Device:", device)

    open_app(device, PACKAGE)

    first_name, last_name = random_name()
    password = random_password()
    phone = random_phone()

    print("First name:", first_name)
    print("Last name :", last_name)
    print("Phone     :", phone)
    print("Password  :", password)

    if click_text_retry(device, "First name", retry=10):
        send_text(device, first_name)

    time.sleep(1)

    if click_text_retry(device, "Last name", retry=10):
        send_text(device, last_name)

    time.sleep(1)

    if click_text_retry(device, "Mobile number", retry=10):
        send_text(device, phone)

    time.sleep(1)

    if click_text_retry(device, "Password", retry=10):
        send_text(device, password)

    with open("Data.txt", "a", encoding="utf-8") as f:
        f.write(f"{phone}|{password}|{first_name}|{last_name}\n")

    # close_app(device, PACKAGE)


if __name__ == "__main__":
    main()
