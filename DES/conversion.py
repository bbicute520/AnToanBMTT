def hex_to_bin(hex_str):
    """Chuyển chuỗi hex sang chuỗi nhị phân 64-bit."""
    return bin(int(hex_str, 16))[2:].zfill(64)

def bin_to_hex(bin_str):
    """Chuyển chuỗi nhị phân sang chuỗi hex."""
    return hex(int(bin_str, 2))[2:].upper().zfill(16)

def bin_to_int(bin_str):
    """Chuyển chuỗi nhị phân sang số nguyên."""
    return int(bin_str, 2)

def int_to_bin(integer, length):
    """Chuyển số nguyên sang chuỗi nhị phân với độ dài cho trước."""
    return bin(integer)[2:].zfill(length)
