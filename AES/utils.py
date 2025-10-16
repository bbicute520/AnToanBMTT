# -*- coding: utf-8 -*-
# ==================================
# CÁC HÀM TIỆN ÍCH CHUNG CHO AES
# ==================================

def bytes_from_hex(hex_str):
    """Chuyển từ chuỗi HEX sang mảng byte."""
    return bytes.fromhex(hex_str)

def split_key_into_words(key_bytes):
    """Chia khóa 128 bit thành 4 word (mỗi word 4 byte)."""
    return [list(key_bytes[i:i + 4]) for i in range(0, 16, 4)]

def rot_word(word):
    """Dịch vòng trái 1 byte."""
    return word[1:] + word[:1]

def xor_words(w1, w2):
    """Thực hiện XOR giữa 2 word."""
    return [a ^ b for a, b in zip(w1, w2)]

def print_word(label, word):
    """In word ra dạng hex đẹp."""
    print(f"{label} = {''.join(format(x, '02X') for x in word)}")
