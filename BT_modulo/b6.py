# 6. SỬ DỤNG ĐỊNH LÝ SỐ DƯ TRUNG HOA ĐỂ TÍNH LŨY THỪA modulo 𝒃 = 𝒂^𝒌 𝒎𝒐𝒅 𝒏
# Input: a = 199; k = 54; n = 43381
# Tìm Output: b =
import math

def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y

def chinese_remainder_theorem(congruences):
    M = 1
    for _, mi in congruences:
        M *= mi
    
    result = 0
    for ai, mi in congruences:
        Mi = M // mi
        gcd, xi, _ = extended_gcd(Mi, mi)
        if gcd != 1:
            raise ValueError("Các modulus không nguyên tố cùng nhau")
        result += ai * Mi * xi
    
    return result % M

def factorize(n):
    factors = {}
    temp = n
    
    while temp % 2 == 0:
        factors[2] = factors.get(2, 0) + 1
        temp //= 2
    i = 3
    while i * i <= temp:
        while temp % i == 0:
            factors[i] = factors.get(i, 0) + 1
            temp //= i
        i += 2
    
    if temp > 1:
        factors[temp] = factors.get(temp, 0) + 1
    
    return factors

def mod_pow_using_crt(a, k, n):
    factors = factorize(n)

    if len(factors) == 1:
        prime = list(factors.keys())[0]
        exponent = factors[prime]
        if exponent == 1:
            return pow(a, k, n)
        else:
            return pow(a, k, n)
    
    moduli = []
    for prime, exp in factors.items():
        moduli.append(prime ** exp)
    
    congruences = []
    for m in moduli:
        ak_mod_m = pow(a, k, m)
        congruences.append((ak_mod_m, m))

    result = chinese_remainder_theorem(congruences)
    return result

a,k,n = 199,54,43381

factors = factorize(n)
print(f"Phân tích {n} thành thừa số nguyên tố: {factors}")

crt_result = mod_pow_using_crt(a, k, n)
print(f"Kết quả tính bằng CRT: {crt_result}")
    
