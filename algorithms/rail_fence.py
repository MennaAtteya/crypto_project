def rail_fence(plaintext,key):
  matrix=['' for _ in range(key)]
  direction_down=False
  row=0
  for char in plaintext:
    matrix[row] += char
    if row==0 or row== key-1:
      direction_down = not direction_down
    row +=1 if direction_down else -1
  return ''.join(matrix)
print(rail_fence('HELLO',2))


def rail_fence_decrypt(ciphertext, key):
    if key <= 0:
        raise ValueError("Key must be a positive integer.")

    if key == 1:
        return ciphertext

    # Create the zigzag pattern
    pattern = []
    row = 0
    direction_down = False

    for _ in ciphertext:
        pattern.append(row)

        if row == 0 or row == key - 1:
            direction_down = not direction_down

        row += 1 if direction_down else -1

    # Count characters in each row
    row_counts = [pattern.count(r) for r in range(key)]

    # Split ciphertext into rows
    rows = []
    position = 0

    for count in row_counts:
        rows.append(list(ciphertext[position:position + count]))
        position += count

    # Reconstruct plaintext following the zigzag pattern
    result = []
    row_positions = [0] * key

    for r in pattern:
        result.append(rows[r][row_positions[r]])
        row_positions[r] += 1

    return ''.join(result)


# Example
ciphertext = "HLOEL"
key = 2

print(rail_fence_decrypt(ciphertext, key))
