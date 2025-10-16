# 4. TÍNH GIÁ TRỊ HÀM EULER phi(n) 
# Input: n = 4346
# Tìm Output: phi(n) =
import math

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

n = 4346

kq = phi(n)
print(f"Giá trị phi({n}) = {kq}")