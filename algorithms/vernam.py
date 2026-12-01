def vernam_encrypt(plaintext,key):
  plaintext=plaintext.upper()
  key=key.upper()
  cipher=""
  for p,k in zip(plaintext,key):
    cipher+=chr((ord(p)-ord('A')) ^ (ord(k)-ord('A'))+ord('A'))
  return cipher
print(vernam_encrypt("HELLO","KEY"))


def vernam_decrypt(ciphertext, key):
    ciphertext = ciphertext.upper()
    key = key.upper()

    if len(ciphertext) != len(key):
        raise ValueError("Ciphertext and key must have the same length.")

    plaintext = ""

    for c, k in zip(ciphertext, key):
        value = (ord(c) - ord('A')) ^ (ord(k) - ord('A'))
        plaintext += chr(value + ord('A'))

    return plaintext
