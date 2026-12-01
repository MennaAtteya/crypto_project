
def get_column_order(key):
    if not key or not key.isalpha():
        raise ValueError("Key must contain English letters only.")

    return sorted(range(len(key)), key=lambda i: (key[i].upper(), i))


def encrypt(plaintext, key):
    if not isinstance(plaintext, str):
        raise ValueError("Plaintext must be a string.")

    if not key or not key.isalpha() or not key.isascii():
        raise ValueError("Key must contain English letters only.")

    key = key.upper()
    columns = len(key)

    rows = [
        plaintext[i:i + columns]
        for i in range(0, len(plaintext), columns)
    ]

    ciphertext = ""

    for col in get_column_order(key):
        for row in rows:
            if col < len(row):
                ciphertext += row[col]

    return ciphertext


def decrypt(ciphertext, key):
    if not isinstance(ciphertext, str):
        raise ValueError("Ciphertext must be a string.")

    if not key or not key.isalpha() or not key.isascii():
        raise ValueError("Key must contain English letters only.")

    key = key.upper()
    columns = len(key)
    length = len(ciphertext)

    if length == 0:
        return ""

    rows_count = (length + columns - 1) // columns
    extra = length % columns

    if extra == 0:
        extra = columns

    column_lengths = [
        rows_count if col < extra else rows_count - 1
        for col in range(columns)
    ]

    column_data = [""] * columns
    position = 0

    for col in get_column_order(key):
        column_length = column_lengths[col]
        column_data[col] = ciphertext[position:position + column_length]
        position += column_length

    plaintext = ""

    for row in range(rows_count):
        for col in range(columns):
            if row < len(column_data[col]):
                plaintext += column_data[col][row]

    return plaintext
