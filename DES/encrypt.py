"""Quá trình mã hóa chính của DES."""

from tables import IP, IP_INV
from bit_operations import permute, xor
from f_function import f_function # Dùng .f_function vì cùng trong package des

def des_encrypt(plaintext_bin, subkeys):
    """Thực hiện mã hóa DES."""
    # Bài 4: Hoán vị ban đầu IP
    permuted_text = permute(plaintext_bin, IP)
    L0 = permuted_text[:32]
    R0 = permuted_text[32:]
    print("--- BÀI 4: TÍNH HOÁN VỊ IP ---")
    print(f"Input M (bin): {plaintext_bin}")
    print(f"Output L0: {L0}")
    print(f"Output R0: {R0}\n")
    
    Li, Ri = L0, R0
    
    for i in range(16):
        print(f"========== CHI TIẾT VÒNG LẶP THỨ {i+1} ==========")
        Li_prev = Li
        Ri_prev = Ri
        
        # Hàm f(Ri-1, Ki)
        ER, A, B, F = f_function(Ri_prev, subkeys[i])
        
        if i == 0: # Chỉ in chi tiết cho vòng 1 theo yêu cầu
            print(f"--- BÀI 5: TÍNH HÀM MỞ RỘNG E[R0] ---")
            print(f"Input R0: {R0}")
            print(f"Output ER0: {ER}\n")
            
            print(f"--- BÀI 6: THỰC HIỆN XOR VỚI K1 ---")
            print(f"Input ER0: {ER}")
            print(f"Input K1:  {subkeys[0]}")
            print(f"Output A:  {A}\n")

            print(f"--- BÀI 7: THỰC HIỆN PHÉP THẾ S-BOX ---")
            print(f"Input A: {A}")
            print(f"Output B = S(A): {B}\n")

            print(f"--- BÀI 8: THỰC HIỆN HOÁN VỊ P ---")
            print(f"Input B: {B}")
            print(f"Output F: {F}\n")
        
        # Bài 9 (vòng 1) & Bài 10 (các vòng sau)
        Li = Ri_prev
        Ri = xor(Li_prev, F)
        
        print(f"--- BÀI {9 if i == 0 else 10}: KẾT QUẢ VÒNG LẶP {i+1} ---")
        print(f"L{i+1}: {Li}")
        print(f"R{i+1}: {Ri}\n")
        
    # Hoán đổi cuối cùng trước khi áp dụng IP-1
    final_swap = Ri + Li # Đây là R16L16
    
    # Bài 11: Hoán vị cuối cùng IP-1
    ciphertext_bin = permute(final_swap, IP_INV)
    print("========= KẾT THÚC 16 VÒNG LẶP =========\n")
    print("--- BÀI 11: THỰC HIỆN HOÁN VỊ IP-1 ---")
    print(f"Input (R16L16): {final_swap}")
    print(f"Output C (bin): {ciphertext_bin}")
    
    return ciphertext_bin