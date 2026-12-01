

def char_to_num(char):
    return ord(char) - ord('A')


def num_to_char(number):
    return chr((number % 26) + ord('A'))


def _validate_key(key_matrix):
    try:
        key = [[int(value) for value in row] for row in key_matrix]
    except (TypeError, ValueError):
        raise ValueError("Key matrix must contain integers.")

    size = len(key)
    if size < 2 or any(len(row) != size for row in key):
        raise ValueError("Key matrix must be square and at least 2x2.")

    return key


def _determinant(matrix, modulus):
    size = len(matrix)
    a = [row[:] for row in matrix]
    determinant = 1

    for column in range(size):
        pivot = next((row for row in range(column, size) if a[row][column] % modulus != 0), None)
        if pivot is None:
            return 0

        if pivot != column:
            a[column], a[pivot] = a[pivot], a[column]
            determinant = -determinant

        pivot_value = a[column][column]
        determinant = (determinant * pivot_value) % modulus

        try:
            inverse = pow(pivot_value, -1, modulus)
        except ValueError:
            return 0

        for row in range(column + 1, size):
            factor = (a[row][column] * inverse) % modulus
            for col in range(column, size):
                a[row][col] = (a[row][col] - factor * a[column][col]) % modulus

    return determinant % modulus


def _inverse_matrix_modulo(matrix, modulus):
    size = len(matrix)
    augmented = [
        [value % modulus for value in row]
        + [1 if row == column else 0 for column in range(size)]
        for row, values in enumerate(matrix)
        for value in []
    ]

    augmented = []
    for row in range(size):
        augmented.append(
            [value % modulus for value in matrix[row]]
            + [1 if row == column else 0 for column in range(size)]
        )

    for column in range(size):
        pivot = next((row for row in range(column, size) if gcd(augmented[row][column], modulus) == 1), None)
        if pivot is None:
            raise ValueError("Key matrix must be invertible modulo 26.")

        augmented[column], augmented[pivot] = augmented[pivot], augmented[column]

        try:
            inverse = pow(augmented[column][column], -1, modulus)
        except ValueError:
            raise ValueError("Key matrix must be invertible modulo 26.")

        augmented[column] = [(value * inverse) % modulus for value in augmented[column]]

        for row in range(size):
            if row == column:
                continue
            factor = augmented[row][column]
            augmented[row] = [
                (value - factor * pivot_value) % modulus
                for value, pivot_value in zip(augmented[row], augmented[column])
            ]

    return [row[size:] for row in augmented]


def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def encrypt(plaintext, key_matrix):
    plaintext = plaintext.upper().replace(" ", "")

    if not plaintext.isalpha() or not plaintext.isascii():
        raise ValueError("Plaintext must contain English letters only.")

    key_matrix = _validate_key(key_matrix)
    size = len(key_matrix)

    if gcd(_determinant(key_matrix, 26), 26) != 1:
        raise ValueError("Key matrix must be invertible modulo 26.")

    if len(plaintext) % size != 0:
        plaintext += "X" * (size - len(plaintext) % size)

    ciphertext = ""

    for i in range(0, len(plaintext), size):
        block = [char_to_num(c) for c in plaintext[i:i + size]]
        encrypted = [
            sum(key_matrix[row][column] * block[column] for column in range(size)) % 26
            for row in range(size)
        ]
        ciphertext += ''.join(num_to_char(n) for n in encrypted)

    return ciphertext


def decrypt(ciphertext, key_matrix):
    ciphertext = ciphertext.upper().replace(" ", "")

    if not ciphertext.isalpha() or not ciphertext.isascii():
        raise ValueError("Ciphertext must contain English letters only.")

    key_matrix = _validate_key(key_matrix)
    size = len(key_matrix)

    if len(ciphertext) % size != 0:
        raise ValueError("Ciphertext length must be divisible by matrix size.")

    inverse_key = _inverse_matrix_modulo(key_matrix, 26)

    plaintext = ""

    for i in range(0, len(ciphertext), size):
        block = [char_to_num(c) for c in ciphertext[i:i + size]]
        decrypted = [
            sum(inverse_key[row][column] * block[column] for column in range(size)) % 26
            for row in range(size)
        ]
        plaintext += ''.join(num_to_char(n) for n in decrypted)

    return plaintext
