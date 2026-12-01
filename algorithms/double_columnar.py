
from algorithms.columnar import encrypt as single_encrypt
from algorithms.columnar import decrypt as single_decrypt


def encrypt(plaintext, key1, key2):
    if not key1 or not key2:
        raise ValueError("Both keys are required.")

    first_pass = single_encrypt(plaintext, key1)
    second_pass = single_encrypt(first_pass, key2)

    return second_pass


def decrypt(ciphertext, key1, key2):
    if not key1 or not key2:
        raise ValueError("Both keys are required.")

    first_pass = single_decrypt(ciphertext, key2)
    plaintext = single_decrypt(first_pass, key1)

    return plaintext
