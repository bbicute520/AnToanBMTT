# 9. TÌM LOGARITHM RỜI RẠC CỦA SỐ b VỚI CƠ SỐ 𝒂 (𝒎𝒐𝒅 𝒏), 𝒌 = 𝐥𝐨𝐠𝒂 𝒃 (𝒎𝒐𝒅 𝒏).
# Input: a = 5; b = 7; n = 17
# Tìm Output: k =
import math

def discrete_log(a, b, n):
    m = math.isqrt(n) + 1

    baby_steps = {}
    aj = 1
    for j in range(m):
        baby_steps[aj] = j
        aj = (aj * a) % n
    
    inv_a_m = pow(a, -m, n)
    
    gamma = b
    for i in range(m):
        if gamma in baby_steps:
            return i * m + baby_steps[gamma]
        gamma = (gamma * inv_a_m) % n
    
    return None

a, b, n = 5,7,17

k = discrete_log(a, b, n)

if k is not None:
    print(f"Output: k = {k}")
else:
    print("Không tìm thấy k")