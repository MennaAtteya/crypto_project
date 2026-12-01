
import string
import math


ALPHABET = string.ascii_uppercase
ALPHABET_SIZE = 26


def gcd(a, b):
    """Return the greatest common divisor of two integers."""
    return math.gcd(a, b)


def mod_inverse(a, m=26):
    """Return the modular multiplicative inverse of a modulo m."""
    a %= m

    for x in range(1, m):
        if (a * x) % m == 1:
            return x

    raise ValueError(f"No modular inverse exists for {a} modulo {m}")


def is_prime(n):
    """Check whether a number is prime."""
    if n < 2:
        return False

    if n == 2:
        return True

    if n % 2 == 0:
        return False

    for i in range(3, math.isqrt(n) + 1, 2):
        if n % i == 0:
            return False

    return True


def clean_alpha(text):
    """Keep English letters and convert them to uppercase."""
    return ''.join(
        char.upper()
        for char in text
        if char.isalpha() and char.isascii()
    )


def validate_alpha_key(key):
    """Validate that a key contains English letters only."""
    if not isinstance(key, str) or not key or not key.isascii() or not key.isalpha():
        raise ValueError("Key must contain English letters only.")

    return key.upper()
