
"""Thuật toán sinh 16 khóa con từ khóa chính."""

from tables import PC1, PC2, SHIFT_SCHEDULE
from bit_operations import permute, left_circular_shift

def generate_subkeys(key_bin):
    """Tạo 16 khóa con từ khóa chính 64-bit."""
    # Bài 1: Tính hoán vị PC1
    key_permuted = permute(key_bin, PC1)
    C0 = key_permuted[:28]
    D0 = key_permuted[28:]
    print(f"--- BÀI 1: TÍNH PC1 ---")
    print(f"Input K (bin): {key_bin}")
    print(f"Output C0: {C0}")
    print(f"Output D0: {D0}\n")

    subkeys = []
    Ci, Di = C0, D0
    
    print(f"--- BÀI 2 & 3: TÍNH CÁC KHÓA CON Ki ---")
    for i in range(16):
        # Bài 2: Dịch vòng Ci, Di
        shift = SHIFT_SCHEDULE[i]
        Ci = left_circular_shift(Ci, shift)
        Di = left_circular_shift(Di, shift)
        
        # Bài 3: Tính khóa Ki
        combined_CD = Ci + Di
        Ki = permute(combined_CD, PC2)
        subkeys.append(Ki)
        
        print(f"Vòng {i+1}:")
        print(f"  C{i+1}: {Ci}")
        print(f"  D{i+1}: {Di}")
        print(f"  K{i+1}: {Ki}")

    print("\n")
    return subkeys