"""GUI-facing adapters for the algorithms in the protected algorithms package."""

from contextlib import redirect_stdout
from dataclasses import dataclass
from functools import lru_cache
from importlib import import_module
from io import StringIO
from math import gcd, isqrt
from typing import Callable, Mapping


Operation = Callable[[str, Mapping[str, str]], str]


@dataclass(frozen=True)
class InputField:
    name: str
    label: str
    default: str = ""


@dataclass(frozen=True)
class AlgorithmSpec:
    category: str
    fields: tuple[InputField, ...]
    encrypt: Operation
    decrypt: Operation
    note: str = ""


@lru_cache(maxsize=None)
def _algorithm_module(name: str):
    # Algorithm modules contain demonstration prints at import time.
    with redirect_stdout(StringIO()):
        return import_module("algorithms." + name)


def _required(values: Mapping[str, str], name: str) -> str:
    value = values.get(name, "").strip()
    if not value:
        raise ValueError(f"{name.replace('_', ' ').capitalize()} is required.")
    return value


def _integer(values: Mapping[str, str], name: str) -> int:
    value = _required(values, name)
    try:
        return int(value)
    except ValueError as error:
        raise ValueError(f"{name.replace('_', ' ').capitalize()} must be an integer.") from error


def _letters(text: str, label: str = "Text", allow_spaces: bool = False) -> str:
    candidate = text.replace(" ", "") if allow_spaces else text
    if not candidate or not candidate.isascii() or not candidate.isalpha():
        raise ValueError(f"{label} must contain English letters only.")
    return candidate.upper()


def _key_letters(values: Mapping[str, str], name: str) -> str:
    return _letters(_required(values, name), f"{name.replace('_', ' ').capitalize()} key")


def _playfair_key(values: Mapping[str, str]) -> str:
    key = _required(values, "key").replace(" ", "")
    return _letters(key, "Keyword")


def _caesar_encrypt(text: str, values: Mapping[str, str]) -> str:
    shift = _integer(values, "shift")
    return _algorithm_module("caesar").caecar_ciper(_letters(text), -shift)


def _caesar_decrypt(text: str, values: Mapping[str, str]) -> str:
    shift = _integer(values, "shift")
    return _algorithm_module("caesar").caecar_ciper(_letters(text), shift)


def _reverse_fixed_decrypt(decrypt_function: Callable[..., str], text: str, *args: object) -> str:
    inverse = {
        decrypt_function(letter, *args): letter
        for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    }
    if len(inverse) != 26:
        raise ValueError("The configured key does not produce a reversible alphabet mapping.")
    try:
        return "".join(inverse[letter] for letter in _letters(text))
    except KeyError as error:
        raise ValueError("The configured key does not produce a reversible alphabet mapping.") from error


def _affine_key(values: Mapping[str, str]) -> tuple[int, int]:
    multiplier = _integer(values, "a")
    offset = _integer(values, "b")
    if multiplier != 5:
        raise ValueError("The existing Affine implementation supports only a = 5.")
    return multiplier, offset


def _affine_encrypt(text: str, values: Mapping[str, str]) -> str:
    _, offset = _affine_key(values)
    implementation = _algorithm_module("affine").affine_cipher
    return _reverse_fixed_decrypt(implementation, text, offset)


def _affine_decrypt(text: str, values: Mapping[str, str]) -> str:
    _, offset = _affine_key(values)
    return _algorithm_module("affine").affine_cipher(_letters(text), offset)


def _multiplicative_key(values: Mapping[str, str]) -> int:
    multiplier = _integer(values, "multiplier")
    if multiplier != 3:
        raise ValueError("The existing Multiplicative implementation supports only multiplier = 3.")
    return multiplier


def _multiplicative_encrypt(text: str, values: Mapping[str, str]) -> str:
    _multiplicative_key(values)
    implementation = _algorithm_module("multiplicative").multiplicative_cipher
    return _reverse_fixed_decrypt(implementation, text)


def _multiplicative_decrypt(text: str, values: Mapping[str, str]) -> str:
    _multiplicative_key(values)
    return _algorithm_module("multiplicative").multiplicative_cipher(_letters(text))


def _playfair_encrypt(text: str, values: Mapping[str, str]) -> str:
    key = _playfair_key(values)
    return _algorithm_module("playfair").playfair_encrypt(_letters(text, allow_spaces=True), key)


def _playfair_decrypt(text: str, values: Mapping[str, str]) -> str:
    key = _playfair_key(values)
    ciphertext = _letters(text, "Ciphertext")
    if len(ciphertext) % 2:
        raise ValueError("Playfair ciphertext must contain an even number of letters.")
    if "J" in ciphertext:
        raise ValueError("Playfair ciphertext cannot contain J; the cipher combines I and J.")
    return _algorithm_module("playfair").playfair_decrypt(ciphertext, key)


def _parse_matrix(value: str) -> list[list[int]]:
    try:
        matrix = [
            [int(item.strip()) for item in row.split(",")]
            for row in value.split(";")
        ]
    except ValueError as error:
        raise ValueError("Enter the Hill key as integers separated by commas, with rows separated by semicolons.") from error
    return matrix


def _hill_encrypt(text: str, values: Mapping[str, str]) -> str:
    plaintext = _letters(text, allow_spaces=True)
    matrix = _parse_matrix(_required(values, "matrix"))
    return _algorithm_module("hill").encrypt(plaintext, matrix)


def _hill_decrypt(text: str, values: Mapping[str, str]) -> str:
    ciphertext = _letters(text, "Ciphertext", allow_spaces=True)
    matrix = _parse_matrix(_required(values, "matrix"))
    return _algorithm_module("hill").decrypt(ciphertext, matrix)


def _vigenere_encrypt(text: str, values: Mapping[str, str]) -> str:
    key = _key_letters(values, "key")
    return _algorithm_module("vigenere").vigenere_encrypt(_letters(text), key)


def _vigenere_decrypt(text: str, values: Mapping[str, str]) -> str:
    key = _key_letters(values, "key")
    return _algorithm_module("vigenere").vigenere_decrypt(_letters(text, "Ciphertext"), key)


def _autokey_encrypt(text: str, values: Mapping[str, str]) -> str:
    key = _key_letters(values, "key")
    return _algorithm_module("autokey").Autokey_encrypt(_letters(text), key)


def _autokey_decrypt(text: str, values: Mapping[str, str]) -> str:
    key = _key_letters(values, "key")
    ciphertext = _letters(text, "Ciphertext")
    plaintext = []
    for index, character in enumerate(ciphertext):
        key_character = key[index] if index < len(key) else plaintext[index - len(key)]
        plain_value = (ord(character) - ord("A") - (ord(key_character) - ord("A"))) % 26
        plaintext.append(chr(plain_value + ord("A")))
    return "".join(plaintext)


def _vernam_values(text: str, values: Mapping[str, str], label: str) -> tuple[str, str]:
    key = _key_letters(values, "key")
    if label == "Text":
        normalized_text = _letters(text, label)
    else:
        normalized_text = text
        if not normalized_text:
            raise ValueError(f"{label} is required.")
    if len(key) != len(normalized_text):
        raise ValueError("Vernam requires a key with exactly the same number of letters as the input.")
    return normalized_text, key


def _vernam_encrypt(text: str, values: Mapping[str, str]) -> str:
    plaintext, key = _vernam_values(text, values, "Text")
    return _algorithm_module("vernam").vernam_encrypt(plaintext, key)


def _vernam_decrypt(text: str, values: Mapping[str, str]) -> str:
    ciphertext, key = _vernam_values(text, values, "Ciphertext")
    return _algorithm_module("vernam").vernam_decrypt(ciphertext, key)


def _rail_key(values: Mapping[str, str]) -> int:
    key = _integer(values, "rails")
    if key <= 0:
        raise ValueError("Rails must be a positive integer.")
    return key


def _rail_fence_encrypt(text: str, values: Mapping[str, str]) -> str:
    key = _rail_key(values)
    return _algorithm_module("rail_fence").rail_fence(text, key)


def _rail_fence_decrypt(text: str, values: Mapping[str, str]) -> str:
    key = _rail_key(values)
    return _algorithm_module("rail_fence").rail_fence_decrypt(text, key)


def _columnar_encrypt(text: str, values: Mapping[str, str]) -> str:
    key = _key_letters(values, "key")
    return _algorithm_module("columnar").encrypt(text, key)


def _columnar_decrypt(text: str, values: Mapping[str, str]) -> str:
    key = _key_letters(values, "key")
    return _algorithm_module("columnar").decrypt(text, key)


def _double_columnar_encrypt(text: str, values: Mapping[str, str]) -> str:
    key1 = _key_letters(values, "key1")
    key2 = _key_letters(values, "key2")
    return _algorithm_module("double_columnar").encrypt(text, key1, key2)


def _double_columnar_decrypt(text: str, values: Mapping[str, str]) -> str:
    key1 = _key_letters(values, "key1")
    key2 = _key_letters(values, "key2")
    return _algorithm_module("double_columnar").decrypt(text, key1, key2)


def _rsa_parameters(values: Mapping[str, str]) -> tuple[int, int, int]:
    p = _integer(values, "p")
    q = _integer(values, "q")
    public_exponent = _integer(values, "e")
    private_exponent = _integer(values, "d")

    def is_prime(number: int) -> bool:
        return number >= 2 and all(number % divisor for divisor in range(2, isqrt(number) + 1))

    if p > 1_000_000 or q > 1_000_000:
        raise ValueError("RSA p and q must not exceed 1,000,000 in this educational interface.")
    if p == q or not is_prime(p) or not is_prime(q):
        raise ValueError("RSA p and q must be distinct prime numbers.")
    modulus = p * q
    if modulus <= 25:
        raise ValueError("RSA modulus p × q must be greater than 25 to encode A–Z.")
    phi = (p - 1) * (q - 1)
    if public_exponent <= 1 or private_exponent <= 0:
        raise ValueError("RSA exponents e and d must be positive, with e greater than 1.")
    if gcd(public_exponent, phi) != 1 or (public_exponent * private_exponent) % phi != 1:
        raise ValueError("RSA exponents must satisfy gcd(e, phi) = 1 and e * d = 1 modulo phi.")
    return modulus, public_exponent, private_exponent


def _rsa_encrypt(text: str, values: Mapping[str, str]) -> str:
    modulus, public_exponent, _ = _rsa_parameters(values)
    rsa = _algorithm_module("rsa")
    plaintext = _letters(text)
    encrypted = [
        pow(rsa.char_to_num(character), public_exponent, modulus)
        for character in plaintext
    ]
    return ", ".join(str(value) for value in encrypted)


def _rsa_decrypt(text: str, values: Mapping[str, str]) -> str:
    modulus, _, private_exponent = _rsa_parameters(values)
    tokens = text.split(",")
    if not tokens or any(not token.strip().isascii() or not token.strip().isdecimal() for token in tokens):
        raise ValueError("RSA ciphertext must be comma-separated non-negative integers.")
    rsa = _algorithm_module("rsa")
    plaintext = []
    for token in tokens:
        value = int(token.strip())
        if value >= modulus:
            raise ValueError(f"RSA ciphertext values must be less than the modulus ({modulus}).")
        decoded = pow(value, private_exponent, modulus)
        if not 0 <= decoded < 26:
            raise ValueError("RSA parameters decoded a value outside the English letter range.")
        plaintext.append(rsa.num_to_char(decoded))
    return "".join(plaintext)


def _dna_values(text: str, values: Mapping[str, str]) -> tuple[str, str]:
    if not text or not text.isascii():
        raise ValueError("Text must contain at least one ASCII character for DNA encoding.")
    key = _required(values, "key")
    if not key.isascii():
        raise ValueError("DNA key must contain ASCII characters only.")
    return text, key


def _dna_encrypt(text: str, values: Mapping[str, str]) -> str:
    plaintext, key = _dna_values(text, values)
    dna = _algorithm_module("dna")
    message_bits = dna.text_to_bits(plaintext)
    key_bits = dna.text_to_bits(key)
    repeated_key = (key_bits * ((len(message_bits) // len(key_bits)) + 1))[:len(message_bits)]
    return dna.bits_to_dna(dna.xor_bits(message_bits, repeated_key))


def _dna_decrypt(text: str, values: Mapping[str, str]) -> str:
    key = _required(values, "key")
    if not key.isascii():
        raise ValueError("DNA key must contain ASCII characters only.")
    ciphertext = text.strip().upper()
    if not ciphertext or not ciphertext.isascii() or any(char not in "ATCG" for char in ciphertext):
        raise ValueError("DNA ciphertext must contain only A, T, C, and G.")
    if len(ciphertext) % 4:
        raise ValueError("DNA ciphertext length must be a multiple of four.")
    dna = _algorithm_module("dna")
    cipher_bits = dna.dna_to_bits(ciphertext)
    key_bits = dna.text_to_bits(key)
    repeated_key = (key_bits * ((len(cipher_bits) // len(key_bits)) + 1))[:len(cipher_bits)]
    plain_bits = dna.xor_bits(cipher_bits, repeated_key)
    return dna.bits_to_text(plain_bits)


ALGORITHMS: dict[str, AlgorithmSpec] = {
    "Caesar Cipher": AlgorithmSpec(
        "Classical", (InputField("shift", "Shift", "3"),),
        _caesar_encrypt, _caesar_decrypt,
    ),
    "Multiplicative Cipher": AlgorithmSpec(
        "Classical", (InputField("multiplier", "Multiplier (fixed by source)", "3"),),
        _multiplicative_encrypt, _multiplicative_decrypt,
        "The existing implementation exposes only the decrypt operation for multiplier 3.",
    ),
    "Affine Cipher": AlgorithmSpec(
        "Classical",
        (InputField("a", "Multiplier a (fixed by source)", "5"), InputField("b", "Offset b", "8")),
        _affine_encrypt, _affine_decrypt,
        "The existing implementation exposes only decryption and uses a = 5.",
    ),
    "Playfair Cipher": AlgorithmSpec(
        "Classical", (InputField("key", "Keyword", "PLAYFAIR EXAMPLE"),),
        _playfair_encrypt, _playfair_decrypt,
        "Playfair combines I/J and adds filler X characters; decryption retains fillers.",
    ),
    "Hill Cipher": AlgorithmSpec(
        "Classical", (InputField("matrix", "Key matrix (rows separated by ;)", "3,3;2,5"),),
        _hill_encrypt, _hill_decrypt,
        "Example matrix: 3,3;2,5. Encryption pads incomplete blocks with X.",
    ),
    "Vigenere Cipher": AlgorithmSpec(
        "Classical", (InputField("key", "Keyword", "KEY"),),
        _vigenere_encrypt, _vigenere_decrypt,
    ),
    "Autokey Cipher": AlgorithmSpec(
        "Classical", (InputField("key", "Initial keyword", "QUEEN"),),
        _autokey_encrypt, _autokey_decrypt,
        "Decryption is supplied by the GUI adapter because the protected module only exposes encryption.",
    ),
    "Vernam Cipher": AlgorithmSpec(
        "Classical", (InputField("key", "Key (same length as text)", "XMCKL"),),
        _vernam_encrypt, _vernam_decrypt,
        "The existing Vernam functions do not round-trip reliably; their source is preserved unchanged.",
    ),
    "Rail Fence Cipher": AlgorithmSpec(
        "Transposition", (InputField("rails", "Number of rails", "2"),),
        _rail_fence_encrypt, _rail_fence_decrypt,
    ),
    "Columnar Transposition": AlgorithmSpec(
        "Transposition", (InputField("key", "Keyword", "ZEBRAS"),),
        _columnar_encrypt, _columnar_decrypt,
    ),
    "Double Columnar": AlgorithmSpec(
        "Transposition",
        (InputField("key1", "First keyword", "ZEBRAS"), InputField("key2", "Second keyword", "CIPHER")),
        _double_columnar_encrypt, _double_columnar_decrypt,
    ),
    "RSA": AlgorithmSpec(
        "Modern",
        (
            InputField("p", "Prime p", "3"),
            InputField("q", "Prime q", "11"),
            InputField("e", "Public exponent e", "3"),
            InputField("d", "Private exponent d", "7"),
        ),
        _rsa_encrypt, _rsa_decrypt,
        "Plaintext uses A-Z; ciphertext is comma-separated integers. Defaults match the protected demo.",
    ),
    "DNA Encryption": AlgorithmSpec(
        "Special", (InputField("key", "Text key", "MYSECRETKEY"),),
        _dna_encrypt, _dna_decrypt,
        "Text is encoded as ASCII bytes, XORed with a repeated key, then represented using A/T/C/G.",
    ),
}


def get_algorithm_spec(name: str) -> AlgorithmSpec:
    try:
        return ALGORITHMS[name]
    except KeyError as error:
        raise ValueError(f"Unknown algorithm: {name}") from error


def run_algorithm(name: str, operation: str, text: str, values: Mapping[str, str]) -> str:
    if not text.strip():
        raise ValueError("Input text is required.")
    spec = get_algorithm_spec(name)
    if operation == "encrypt":
        return spec.encrypt(text, values)
    if operation == "decrypt":
        return spec.decrypt(text, values)
    raise ValueError(f"Unknown operation: {operation}")
