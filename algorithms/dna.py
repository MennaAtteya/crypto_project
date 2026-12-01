
def xor_encrypt_decrypt(plaintext_bits, key_bits):

    if len(plaintext_bits) != len(key_bits):
        raise ValueError("طول النص والمفتاح لازم يكون متساوي")


    ciphertext_bits = [p ^ k for p, k in zip(plaintext_bits, key_bits)]
    return ciphertext_bits


# مثال:

plaintext = [0, 1, 0, 1, 0, 1, 0]
# مفتاح عشوائي (Key)
key = [1, 1, 0, 1, 0, 0, 1]

# التشفير
cipher = xor_encrypt_decrypt(plaintext, key)
print("Ciphertext:", cipher)

# فك التشفير (نفس العملية)
recovered = xor_encrypt_decrypt(cipher, key)
print("Recovered Plaintext:", recovered)

dna_map = {
    'A': '00',
    'T': '01',
    'C': '10',
    'G': '11'
}

# عكس القاموس عشان نرجع النص الأصلي أثناء فك التشفير
reverse_dna_map = {v: k for k, v in dna_map.items()}

print(dna_map)
print(reverse_dna_map)

def text_to_bits(text):
    return ''.join(format(ord(ch), '08b') for ch in text)
text_to_bits("HELLO")

def bits_to_text(bits):
    chars = [bits[i:i+8] for i in range(0, len(bits), 8)]
    #print(chars)
    return ''.join(chr(int(b, 2)) for b in chars)
bits_to_text('0100100001100101011011000110110001101111')

def xor_bits(bits1, bits2):
    return ''.join(str(int(a) ^ int(b)) for a, b in zip(bits1, bits2))
print(xor_bits("1010", "1100"))

def bits_to_dna(bits):
    return ''.join(reverse_dna_map[bits[i:i+2]] for i in range(0, len(bits), 2))

def dna_to_bits(dna):
    return ''.join(dna_map[ch] for ch in dna)

print(bits_to_dna("1110"))
print(dna_to_bits("TT"))


message = "HELLO WORLD"
key = "MYSECRETKEY"

#  1- تحويل النصوص إلى bits
msg_bits = text_to_bits(message)
key_bits = text_to_bits(key)

# تقصير أو تكرار المفتاح عشان يساوي طول الرسالة
key_bits = (key_bits * ((len(msg_bits) // len(key_bits)) + 1))[:len(msg_bits)]

# 2- تشفير XOR
cipher_bits = xor_bits(msg_bits, key_bits)

# 3- تحويل لbits إلى DNA
encrypted_dna = bits_to_dna(cipher_bits)
print("Encrypted DNA Message:", encrypted_dna)

# 4- فك التشفير
cipher_bits_back = dna_to_bits(encrypted_dna)
decrypted_bits = xor_bits(cipher_bits_back, key_bits)
decrypted_text = bits_to_text(decrypted_bits)
print("Decrypted Text:", decrypted_text)
