def generate_key_matrix(key):
    key = key.upper().replace("J", "I")
    matrix = []
    used=set()
    for char in key:
        if char.isalpha() and char not in used:
            matrix.append(char)
            used.add(char)
    for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if char not in used:
            matrix.append(char)
            used.add(char)
    return [matrix[i:i+5] for i in range(0, 25, 5)]

generate_key_matrix("PLAYFAIR EXAMPLE")

def prepare_text(text):
    text = text.upper().replace("J", "I").replace(" ", "")
    pairs=[]
    i=0
    while i<len(text):
      a=text[i]
      if i+1 < len(text):
        b=text[i+1]
        if a==b:
          pairs.append(a+'X')
          i+=1
        else:
          pairs.append(a+b)
          i+=2
      else:
        pairs.append(a+'X')
        i+=1
    return pairs

prepare_text("HIfETHEGOLDINTHETREEUMPo")

def find_position(matrix, char):
    for row in range(5):
        for col in range(5):
            if matrix[row][col] == char:
                return (row, col)
    return None

def encrypt_pairs(a,b,matrix):
  row1, col1 = find_position(matrix, a)
  row2, col2 = find_position(matrix, b)

  if row1 == row2:
    return matrix[row1][(col1 + 1) % 5] + matrix[row2][(col2 + 1) % 5]
  elif col1 == col2:
    return matrix[(row1 + 1) % 5][col1] + matrix[(row2 + 1) % 5][col2]
  else:
    return matrix[row1][col2] + matrix[row2][col1]

def decrypt_pairs(a,b,matrix):
  row1, col1 = find_position(matrix, a)
  row2, col2 = find_position(matrix, b)
  if row1 == row2:
    return matrix[row1][(col1 - 1) % 5] + matrix[row2][(col2 - 1)%5]
  elif col1 == col2:
    return matrix[(row1 - 1) % 5][col1] + matrix[(row2 - 1) % 5][col2]
  else:
    return matrix[row1][col2] + matrix[row2][col1]  

def playfair_encrypt(plaintext, key):
    matrix = generate_key_matrix(key)
    pairs = prepare_text(plaintext)
    ciphertext="".join(encrypt_pairs(a,b,matrix)for a,b in pairs)
    return ciphertext

def playfair_decrypt(ciphertext,key):
  matrix = generate_key_matrix(key)
  pairs = [ciphertext[i:i+2]for i in range(0,len(ciphertext),2)]
  plaintext ="".join(decrypt_pairs(a,b,matrix)for a,b in pairs)
  return plaintext

key="PLAYFAIR EXAMPLE"
text ="HIDETHEGOLDINTHETREESTUMP"


cipher =playfair_encrypt(text,key)
print("Ciphertext:",cipher)
plain=playfair_decrypt(cipher,key)
print("Plaintext:",plain)  