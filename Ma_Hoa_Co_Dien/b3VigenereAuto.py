
def vigenere_autokey_encrypt(plaintext: str, key: str) -> str:
    plaintext = plaintext.upper()
    key = key.upper()
    
   
    if len(key) < len(plaintext):
        key += plaintext[:len(plaintext) - len(key)]
    
    ciphertext = ""
    
    
    for p, k in zip(plaintext, key):
        if p.isalpha():
            shift = (ord(p) - ord('A') + (ord(k) - ord('A'))) % 26
            ciphertext += chr(shift + ord('A'))
        else:
            ciphertext += p
    
    return ciphertext

if __name__ == "__main__":
    M = "HONESTYISTHEBE"
    K = "ABADBE"
    C = vigenere_autokey_encrypt(M, K)
    print(f"Plaintext: {M}")
    print(f"Key: {K}")
    print(f"Ciphertext: {C}")
