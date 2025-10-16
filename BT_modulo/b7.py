# 7. SỬ DỤNG ĐỊNH LÝ SỐ DƯ TRUNG HOA ĐỂ GIẢI HỆ PHƯƠNG TRÌNH MODULO.
# 𝒙 𝒎𝒐𝒅 𝒎𝟏 = 𝒂𝟏
# 𝒙 𝒎𝒐𝒅 𝒎𝟐 = 𝒂𝟐
# 𝒙 𝒎𝒐𝒅 𝒎𝟑 = 𝒂3
# Input: m1 = 13; m2 = 17; m3 = 19; a1 = 6; a2 = 8; a3 = 14;
# Tìm Output: x =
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
            raise ValueError(f"Các modulus không nguyên tố cùng nhau. gcd({Mi}, {mi}) = {gcd}")
        
        result += ai * Mi * xi
    
    return result % M

def solve_crt_system(m1, m2, m3, a1, a2, a3 ):
    
    congruences = [(a1, m1), (a2, m2), (a3, m3)]
    
    # print("Hệ phương trình đồng dư:")
    # for i, (ai, mi) in enumerate(congruences, 1):
    #     print(f"x ≡ {ai} (mod {mi})")
    
    # print(f"\nKiểm tra tính nguyên tố cùng nhau:")
    # print(f"gcd({m1}, {m2}) = {extended_gcd(m1, m2)[0]}")
    # print(f"gcd({m1}, {m3}) = {extended_gcd(m1, m3)[0]}")
    # print(f"gcd({m2}, {m3}) = {extended_gcd(m2, m3)[0]}\n")
    
    return chinese_remainder_theorem(congruences)

m1,m2,m3,a1,a2,a3 = 13,17,19,6,8,14

result1 = solve_crt_system(m1, m2, m3, a1, a2, a3)
print(f"Kết quả là : {result1}")
