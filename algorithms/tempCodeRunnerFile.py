
import numpy as np
from sympy import Matrix


def char_to_num(char):
    return ord(char) - ord('A')


def num_to_char(number):
    return chr((number % 26) + ord('A'))


def encrypt(plaintext, key_matrix):
    plaintext = plaintext.upper().replace(" ", "")

    if not plaintext.isalpha() or not plaintext.isascii():
        raise ValueError("Plaintext must contain English letters only.")

    key_matrix = np.array(key_matrix, dtype=int)

    if key_matrix.ndim != 2 or key_matrix.shape[0] != key_matrix.shape[1]:
        raise ValueError("Key matrix must be square.")

    size = len(key_matrix)

    if size < 2:
        raise ValueError("Key matrix must be at least 2x2.")

    try:
        Matrix(key_matrix.tolist()).inv_mod(26)
    except Exception:
        raise ValueError("Key matrix must be invertible modulo 26.")

    if len(plaintext) % size != 0:
        plaintext += "X" * (size - len(plaintext) % size)

    ciphertext = ""

    for i in range(0, len(plaintext), size):
        block = np.array(
            [char_to_num(c) for c in plaintext[i:i + size]]
        )

        encrypted = np.dot(key_matrix, block) % 26

        ciphertext += ''.join(
            num_to_char(n) for n in encrypted
        )

    return ciphertext


def decrypt(ciphertext, key_matrix):
    ciphertext = ciphertext.upper().replace(" ", "")

    if not ciphertext.isalpha() or not ciphertext.isascii():
        raise ValueError("Ciphertext must contain English letters only.")

    key_matrix = np.array(key_matrix, dtype=int)

    if key_matrix.ndim != 2 or key_matrix.shape[0] != key_matrix.shape[1]:
        raise ValueError("Key matrix must be square.")

    size = len(key_matrix)

    if size < 2:
        raise ValueError("Key matrix must be at least 2x2.")

    if len(ciphertext) % size != 0:
        raise ValueError("Ciphertext length must be divisible by matrix size.")

    try:
        inverse_key = np.array(
            Matrix(key_matrix.tolist()).inv_mod(26).tolist(),
            dtype=int
        )
    except Exception:
        raise ValueError("Key matrix must be invertible modulo 26.")

    plaintext = ""

    for i in range(0, len(ciphertext), size):
        block = np.array(
            [char_to_num(c) for c in ciphertext[i:i + size]]
        )

        decrypted = np.dot(inverse_key, block) % 26

        plaintext += ''.join(
            num_to_char(n) for n in decrypted
        )

    return plaintext
