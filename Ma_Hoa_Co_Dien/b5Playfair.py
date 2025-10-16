def generate_playfair_matrix(key: str):
    key = key.upper().replace("J", "I")
    matrix = []
    used = set()

  
    for ch in key:
        if ch.isalpha() and ch not in used:
            matrix.append(ch)
            used.add(ch)

   
    for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        if ch == "J":
            continue
        if ch not in used:
            matrix.append(ch)
            used.add(ch)


    return [matrix[i:i+5] for i in range(0, 25, 5)]

def find_position(matrix, letter):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == letter:
                return i, j
    return None, None

def playfair_encrypt(plaintext: str, key: str) -> str:
  
    plaintext = plaintext.upper().replace("J", "I")
    plaintext = ''.join(ch for ch in plaintext if ch.isalpha())

   
    matrix = generate_playfair_matrix(key)

 
    pairs = []
    i = 0
    while i < len(plaintext):
        a = plaintext[i]
        b = ""
        if i + 1 < len(plaintext):
            b = plaintext[i + 1]
            if a == b:
                b = "X"
                i += 1
            else:
                i += 2
        else:
            b = "X"
            i += 1
        pairs.append((a, b))

   
    ciphertext = ""
    for a, b in pairs:
        row1, col1 = find_position(matrix, a)
        row2, col2 = find_position(matrix, b)

        if row1 == row2:  
            ciphertext += matrix[row1][(col1 + 1) % 5]
            ciphertext += matrix[row2][(col2 + 1) % 5]
        elif col1 == col2: 
            ciphertext += matrix[(row1 + 1) % 5][col1]
            ciphertext += matrix[(row2 + 1) % 5][col2]
        else: 
            ciphertext += matrix[row1][col2]
            ciphertext += matrix[row2][col1]

    return ciphertext


if __name__ == "__main__":
    M = "SOFARSOGOODSO"
    K = "EASTORW"
    C = playfair_encrypt(M, K)
    print(f"Plaintext : {M}")
    print(f"Key       : {K}")
    print(f"Ciphertext: {C}")
