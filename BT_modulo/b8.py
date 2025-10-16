# 8. KIỂM TRA SỐ NGUYÊN A CÓ LÀ MỘT CĂN NGUYÊN THỦY CỦA SỐ NGUYÊN N?
# Input: a = 11; n = 331
# Tìm Output: a có là căn nguyên thủy của n không?
import math
from collections import Counter

def factorize(n):
    factors = []
    temp = n
    
    while temp % 2 == 0:
        factors.append(2)
        temp //= 2
    
    i = 3
    while i * i <= temp:
        while temp % i == 0:
            factors.append(i)
            temp //= i
        i += 2
    
    if temp > 1:
        factors.append(temp)
    
    return factors

def euler_totient(n):
    if n == 1:
        return 1
    
    factors = factorize(n)
    unique_factors = set(factors)
    
    result = n
    for p in unique_factors:
        result *= (p - 1)
        result //= p
    
    return result

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def is_primitive_root(a, n):

    gcd_an = gcd(a, n)
    print(f"\n1. Kiểm tra gcd({a}, {n}) = {gcd_an}")
    
    if gcd_an != 1:
        print(f" KHÔNG THỎA MÃN: gcd({a}, {n}) = {gcd_an} ≠ 1")
        print(f" {a} KHÔNG là căn nguyên thủy của {n}")
        return False
    
    print(f"THỎA MÃN: gcd({a}, {n}) = 1")
    
    phi_n = euler_totient(n)
    print(f"\n2. Tính φ({n}) = {phi_n}")
    
    phi_factors = factorize(phi_n)
    unique_phi_factors = set(phi_factors)
    
    print(f"   Phân tích φ({n}) = {phi_n} thành thừa số nguyên tố: {phi_factors}")
    
    print(f"\n3. Kiểm tra a^(φ(n)/p) ≠ 1 (mod n) với mọi ước nguyên tố p của φ(n):")
    
    is_primitive = True
    for p in unique_phi_factors:
        exponent = phi_n // p
        result = pow(a, exponent, n)
        condition = result != 1
        
        print(f"   Với p = {p}:")
        print(f"   - Số mũ: {phi_n} / {p} = {exponent}")
        print(f"   - Tính {a}^{exponent} mod {n} = {result}")
        print(f"   - Kiểm tra: {result} ≠ 1 → {condition}")
        
        if not condition:
            is_primitive = False
            print(f"KHÔNG THỎA MÃN với p = {p}")
        else:
            print(f"THỎA MÃN với p = {p}")
    
    if is_primitive:
        print(f"KẾT LUẬN: {a} LÀ căn nguyên thủy của {n}")
        print(f"Vì:")
        print(f"1. gcd({a}, {n}) = 1")
        print(f"2. Bậc của {a} modulo {n} = φ({n}) = {phi_n}")
    else:
        print(f"KẾT LUẬN: {a} KHÔNG là căn nguyên thủy của {n}")
    
    return is_primitive

a,n = 11,331

result = is_primitive_root(a, n)

