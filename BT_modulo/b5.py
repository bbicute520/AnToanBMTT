# 5. SỬ DỤNG ĐỊNH LÝ EULER ĐỂ TÍNH LŨY THỪA MODULO 𝒃 = 𝒂^𝒎 𝒎𝒐𝒅 𝒏 
# Input: a = 29; m = 3196; n = 300
# Tìm Output: b =

import math
import sys

def check(m):
    if m < 2:
        return False
    for i in range(2, int(math.sqrt(m)) + 1):
        if m % i == 0:
            return False
    return True

def power_mod(a, m, n) :
    if m == 0 : return 1
    half = power_mod(a, m//2, n) % n
    if m % 2 == 0 :
        return (half * half) % n
    else :
        return (half * half * a) % n
    
def phi(n):
    if n == 1:
        return 1
    result = n
    p = 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
            result -= result // p
        p += 1
    if n > 1:
        result -= result // n
    return result

def euler(a,m,n) :
    if check(n) == 0 :
        b = phi(n)
        return power_mod(a,m % b,n)

a,m,n = 29,3196,300

if check(n) != 0 :
    print("n là số nguyên tố không áp dụng được ĐL Euler")
    sys.exit(0)

kq = euler(a, m, n)

print(f"{a}^{m} mod {n} = {kq}")