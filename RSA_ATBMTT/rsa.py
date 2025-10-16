from maths import mod_inverse

def rsa():
    print("\n\n" + "="*25, "BÀI 2 & 3: RSA", "="*25)

    p = 37
    q = 53
    e = 47
    M = 41

    print("\n--- a, b) Tạo cặp khóa ---")
    n = p * q
    phi_n = (p - 1) * (q - 1)
    d = mod_inverse(e, phi_n)

    print(f"   - n = {n}")
    print(f"   - φ(n) = {phi_n}")
    print(f"   - d = {d}")
    print(f"   => PU = {{e, n}} = {{{e}, {n}}}")
    print(f"   => PR = {{d, n}} = {{{d}, {n}}}")

    # --- Bài toán 1: Chữ ký số ---
    print("\n--- BÀI TOÁN 1 ---")
    C1 = pow(M, d, n)
    print(f"   C = {M}^{d} mod {n} = {C1}")
    M1 = pow(C1, e, n)
    print(f"   Giải mã: M' = {M1}")

    # --- Bài toán 2: Bảo mật ---
    print("\n--- BÀI TOÁN 2 ---")
    C2 = pow(M, e, n)
    print(f"   C = {M}^{e} mod {n} = {C2}")
    M2 = pow(C2, d, n)
    print(f"   Giải mã: M' = {M2}")
