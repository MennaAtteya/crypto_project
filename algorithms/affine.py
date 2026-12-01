#Encryption
def affine_cipher(text, a,b):
  cipher_list =[]
  for char in text:
    base=ord('A') if char.isupper() else ord('a')
    position=ord(char)-base
    c=(a*position+b)%26
    new_char=chr(c+base)
    cipher_list.append(new_char)
  t="".join(cipher_list)
  return t

print(affine_cipher("affinecipher", 5,8))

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

x = mod_inverse(5, 26)

def affine_cipher(text,b):
  cipher_list =[]
  for char in text:
    base=ord('A') if char.isupper() else ord('a')
    position=ord(char)-base
    d=x*(position-b)%26
    new_char=chr(d+base)
    cipher_list.append(new_char)
  t="".join(cipher_list)
  return t

print(affine_cipher("ihhwvcswfrcp",8))
