def char_to_num(char):
  return ord(char.upper())-ord('A')

def num_to_char(num):
  return chr(num+ord('A'))
p=3
q=11
n=p*q
phi=(p-1)*(q-1)
e=3
d=7 # لان (3*7)%20=1
plaintext="CAT"

cipher=[(char_to_num(c) ** e) % n for c in plaintext]
print(cipher)


decryption=[(c ** d)% n for c in cipher]
decryption_text=''.join([num_to_char(c) for c in decryption])
print(decryption_text)

