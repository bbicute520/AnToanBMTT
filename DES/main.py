"""
File chính để thực thi mã hóa DES.
Chạy file này để xem kết quả.
"""
from conversion import hex_to_bin, bin_to_hex
from key_schedule import generate_subkeys
from encrypt import des_encrypt

def main():
    """Hàm chính điều khiển luồng thực thi của chương trình."""
    # Dữ liệu đầu vào
    K_hex = "17FFCC5ADBF3EA87"
    M_hex = "E36B4C92DE9AD726"
    
    print(f"INPUT BAN ĐẦU:")
    print(f"K (hex): {K_hex}")
    print(f"M (hex): {M_hex}\n")
    
    # Chuyển đổi sang nhị phân
    K_bin = hex_to_bin(K_hex)
    M_bin = hex_to_bin(M_hex)

    # PHẦN 1: SINH KHÓA
    subkeys = generate_subkeys(K_bin)
    
    # PHẦN 2: MÃ HÓA
    ciphertext_bin = des_encrypt(M_bin, subkeys)
    
    # Chuyển kết quả cuối cùng sang hex
    ciphertext_hex = bin_to_hex(ciphertext_bin)
    
    print("\n--- OUTPUT CUỐI CÙNG ---")
    print(f"Ciphertext (hex): {ciphertext_hex}")

    # Kiểm tra kết quả
    expected_C_hex = "01A0C50A7FA4CF5A"
    print(f"Expected C (hex): {expected_C_hex}")

# Điểm bắt đầu của chương trình
if __name__ == "__main__":
    main()