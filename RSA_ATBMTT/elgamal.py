from maths import mod_inverse

def elgamal():
    print("\n\n" + "="*25, "BÀI 4: ELGAMAL", "="*25)

    q = 7919
    a = 7
    xA = 323
    M = 364
    k = 223

    print("\na) An tạo khóa công khai:")
    yA = pow(a, xA, q)
    print(f"   - yA = {a}^{xA} mod {q} = {yA}")

    print("\nb) Ba mã hóa thông điệp:")
    C1 = pow(a, k, q)
    K_enc = pow(yA, k, q)
    C2 = (K_enc * M) % q
    print(f"   - C1 = {C1}")
    print(f"   - C2 = {C2}")
    print(f"   => Bản mã = ({C1}, {C2})")

    print("\nc) An giải mã:")
    K_dec = pow(C1, xA, q)
    K_inv = mod_inverse(K_dec, q)
    M_decrypted = (C2 * K_inv) % q
    print(f"   - M' = {M_decrypted}")
