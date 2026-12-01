from algorithms.hill import encrypt, decrypt


def test_hill_cipher():
    key = [
        [3, 3],
        [2, 5]
    ]

    message = "HELLO"

    cipher = encrypt(message, key)
    plain = decrypt(cipher, key)

    assert cipher == "HIOZHN"
    assert plain == "HELLOX"