def Autokey_encrypt(plaintext,key):
  plaintext=plaintext.upper()
  key=key.upper()
  full_key=key+plaintext
  cipher=""

  for i in range(len(plaintext)):
    p=ord(plaintext[i])-ord('A')
    k=ord(full_key[i])-ord('A')
    c=(p+k)%26
    cipher+=chr(c+ord('A'))
  return cipher
print(Autokey_encrypt("Attackatdawn","queen"))