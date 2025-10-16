# 3. SỬ DỤNG ĐỊNH LÝ FERMAT ĐỂ TÍNH LŨY THỪA MODULO 𝒃 = 𝒂^𝒎 𝒎𝒐𝒅 n
# Input: a = 479; m = 822; n = 6803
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

def fermat(a,m,n) :
    if check(n) :
        if (m <= n) :
            return power_mod(a, m, n)
        elif a%n != 0  :    
            return power_mod(a,m % (n-1),n)
        elif a>0 :
 
            return power_mod(a,m//a+m%n,n)

a,m,n = 479,822,6803

if check(n) == 0:
    print("n không phải số nguyên tố không áp dụng được ĐL Fermat")
    sys.exit(0)

b = fermat(a, m, n)
print(f"{a}^{m} mod {n} = {b}")
