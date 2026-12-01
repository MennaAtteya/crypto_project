#Encryption
def caecar_ciper(text,shift):
    ciper_list =[]
    for char in text:
        base=ord('A') if char.isupper() else ord('a')
        position=ord(char)-base
        c=(position+shift)%26
        new_char=chr(c+base)
        ciper_list.append(new_char)
        t="".join(ciper_list)
    return t    
print(caecar_ciper("dcodex",3))


#Decryption
def caecar_ciper(text,shift):
    ciper_list =[]
    for char in text:
        base=ord('A') if char.isupper() else ord('a')
        position=ord(char)-base
        d=(position-shift)%26
        new_char=chr(d+base)
        ciper_list.append(new_char)
        t="".join(ciper_list)
    return t    
print(caecar_ciper("gfrgha",3))