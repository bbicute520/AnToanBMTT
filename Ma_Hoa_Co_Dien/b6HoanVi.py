def transposition_encrypt(plaintext: str, key: int) -> str:
    plaintext = plaintext.upper().replace(" ", "")
    
    while len(plaintext) % key != 0:
        plaintext += "X"

    rows = [plaintext[i:i+key] for i in range(0, len(plaintext), key)]

   
    ciphertext = ""
    for col in range(key):
        for row in rows:
            ciphertext += row[col]

    return ciphertext

if __name__ == "__main__":
    M = "WHENINROMEDOASTHER"
    K = 4
    C = transposition_encrypt(M, K)
    print(f"Plaintext : {M}")
    print(f"Key       : {K}")
    print(f"Ciphertext: {C}")
