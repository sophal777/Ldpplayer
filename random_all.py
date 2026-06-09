import random
import string

FIRST_NAMES = ["Dara", "Sokha", "Vanna", "Pisey", "Sophal", "Srey", "Ratha"]
LAST_NAMES = ["Chan", "Kim", "Heng", "Ly", "Sok", "Keo", "Lim"]


def random_name():
    return random.choice(FIRST_NAMES), random.choice(LAST_NAMES)


def random_password(prefix="Sophal"):
    letters = ''.join(random.choices(string.ascii_letters, k=3))
    nums = random.randint(1000, 9999)
    return f"{prefix}{letters}{nums}"


def random_phone(prefix="096"):
    return prefix + str(random.randint(1000000, 9999999))
