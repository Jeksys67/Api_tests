import random
import string


SPECIAL_CHARS = '!#$%&()*+,-./:;<=>?@[]^_`{|}~'


def generate_password(
    length: int = 12,
    use_lower: bool = True,
    use_upper: bool = True,
    use_digits: bool = True,
    use_special: bool = True) -> str:
    charsets = []

    if use_lower:
        charsets.append(string.ascii_lowercase)

    if use_upper:
        charsets.append(string.ascii_uppercase)

    if use_digits:
        charsets.append(string.digits)

    if use_special:
        charsets.append(SPECIAL_CHARS)

    if not charsets:
        raise ValueError("At least one character group must be enabled")

    if length < len(charsets):
        raise ValueError("Password length is too small for enabled groups")

    password = []

    for charset in charsets:
        password.append(random.choice(charset))

    all_chars = "".join(charsets)

    while len(password) < length:
        password.append(random.choice(all_chars))

    random.shuffle(password)

    return "".join(password)