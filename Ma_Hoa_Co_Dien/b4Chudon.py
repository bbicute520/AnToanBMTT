def monoalphabetic_encrypt(plaintext: str, key: str) -> str:
    
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    
    plaintext = plaintext.upper()
    key = key.upper()
    
    mapping = {a: k for a, k in zip(alphabet, key)}
    
    ciphertext = ""
    for ch in plaintext:
        if ch.isalpha():  
            ciphertext += mapping[ch]
        else:             
            ciphertext += ch
    return ciphertext


if __name__ == "__main__":
    M = "LIKEFATHERLIKESO"
    K = "LYFGMKNERXJPQIVATOHSZDBUCW"
    C = monoalphabetic_encrypt(M, K)
    print(f"Plaintext : {M}")
    print(f"Key       : {K}")
    print(f"Ciphertext: {C}")
