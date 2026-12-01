def vigenere_encrypt(plaintext,key):
  cipher=""
  plaintext=plaintext.upper()
  key=key.upper()
  key_index=0

  for p in plaintext:
    k=ord(key[key_index % len(key)])-ord('A')
    c=chr((ord(p)-ord('A')+ k) %26+ord('A'))
    cipher+=c
    key_index +=1
  return cipher
print(vigenere_encrypt("hello","key"))



def vigenere_decrypt(ciphertext, key):
    plaintext = ""
    ciphertext = ciphertext.upper()
    key = key.upper()
    key_index = 0

    for c in ciphertext:
        k = ord(key[key_index % len(key)]) - ord('A')
        p = chr((ord(c) - ord('A') - k) % 26 + ord('A'))
        plaintext += p
        key_index += 1

    return plaintext


print(vigenere_decrypt("RIJVS", "KEY"))
