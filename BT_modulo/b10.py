# 10. TÍNH CÁC BIỂU THỨC MODULO CƠ BẢN
# 𝑨𝟏 = (𝒂^𝒙 + 𝒃^𝒚) 𝒎𝒐𝒅 𝒏
# 𝑨𝟐 = (𝒂^𝒙 − 𝒃^𝒚) 𝒎𝒐𝒅 𝒏
# 𝑨𝟑 = (𝒂^𝒙∗ 𝒃^𝒚) 𝒎𝒐𝒅 𝒏
# 𝑨𝟒 = (𝒃^𝒚)−𝟏 𝒎𝒐𝒅 𝒏
# 𝑨𝟓 = (𝒂^𝒙/𝒃^𝒚) 𝒎𝒐𝒅 𝒏
# Input: a = 71; b = 11; x = 419; y = 369; n = 181
# Tìm Output: A1 = ; A2 = ; A3 = ; A4 = ; A5 = ?

def mod_pow(base, exp, mod):
    return pow(base, exp, mod)

def mod_inverse(a, n):
    return pow(a, -1, n)


a, b, x, y, n = 71,11,419,369,181
    
a_x = mod_pow(a, x, n)
b_y = mod_pow(b, y, n)
    
A1 = (a_x + b_y) % n
A2 = (a_x - b_y) % n
A3 = (a_x * b_y) % n
A4 = mod_inverse(b_y, n)
A5 = (a_x * A4) % n
    
print(f"A1 = {A1}")
print(f"A2 = {A2}")
print(f"A3 = {A3}")
print(f"A4 = {A4}")
print(f"A5 = {A5}")