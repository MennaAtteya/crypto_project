#Encryption
def multiplicative_cipher(text, shift):
  cipher_list =[]
  for char in text:
    base=ord('A') if char.isupper() else ord('a')
    position=ord(char)-base
    c=(position*shift)%26
    new_char=chr(c+base)
    cipher_list.append(new_char)
  t="".join(cipher_list)
  return t

print(multiplicative_cipher("HELLO",3))

#Decryption
from math import gcd

# Find modular inverse
def mod_inverse(k, m):

    if gcd(k, m) != 1:
        return None

    for x in range(1, m):
        if (k * x) % m == 1:
            return x

    return None

x = mod_inverse(3, 26)

def multiplicative_cipher(text):
  cipher_list =[]
  for char in text:
    base=ord('A') if char.isupper() else ord('a')
    position=ord(char)-base
    d=(position*x)%26
    new_char=chr(d+base)
    cipher_list.append(new_char)
  t="".join(cipher_list)
  return t
print(multiplicative_cipher("VMHHQ"))