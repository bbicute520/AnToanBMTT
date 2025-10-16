# 1. TÍNH LŨY THỪA MODULO 𝒃 = 𝒂^𝒎 𝒎𝒐𝒅 𝒏 BẰNG CÁCH HẠ BẬC LŨY THỪA
# Input: a = 419; m = 6217; n = 6217
# Tìm Output: b =

def power_mod(a, m, n) :
    if m == 0 : return 1
    half = power_mod(a, m//2, n) % n
    if m % 2 == 0 :
        return (half * half) % n
    else :
        return (half * half * a) % n

a,m,n = 419,6217,6217

b = power_mod(a, m, n)
print(f"{a}^{m} mod {n} = {b}")
