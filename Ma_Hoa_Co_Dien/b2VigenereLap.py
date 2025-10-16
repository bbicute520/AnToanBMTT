def vigenere_repeat_encrypt(plaintext: str, key: str) -> str:
   
    P = ''.join(ch for ch in plaintext.upper() if ch.isalpha())
    K = ''.join(ch for ch in key.upper() if ch.isalpha())

    full_key = (K * ((len(P) + len(K) - 1) // len(K)))[:len(P)]

    C = []
    for p, k in zip(P, full_key):
        cp = (ord(p) - ord('A') + (ord(k) - ord('A'))) % 26
        C.append(chr(cp + ord('A')))
    return ''.join(C), full_key

if __name__ == "__main__":
    M = "HONESTYISTHEBE"
    K = "ABADBE"
    C, full_k = vigenere_repeat_encrypt(M, K)
    print(f"Plaintext : {M}")
    print(f"Key       : {K}")
    print(f"Full key  : {full_k}")
    print(f"Ciphertext: {C}")
