# -*- coding: utf-8 -*-
# =========================================
# PHẦN 1: SINH 10 KHÓA Ki TỪ KHÓA K
# =========================================
from table import Sbox, Rcon
from utils import bytes_from_hex, split_key_into_words, rot_word, xor_words, print_word

def sub_word(word):
    """Thay thế từng byte bằng bảng S-box."""
    return [Sbox[b] for b in word]

def key_expansion(key_hex):
    """Sinh 11 khóa (K0..K10) từ khóa đầu vào K (128-bit)."""
    key_bytes = bytes_from_hex(key_hex)
    words = split_key_into_words(key_bytes)

    print("\n=== PHẦN 1: SINH 10 KHÓA CON ===")
    for i, w in enumerate(words):
        print_word(f"w{i}", w)

    for i in range(4, 44):
        temp = words[i - 1]
        if i % 4 == 0:
            temp = xor_words(sub_word(rot_word(temp)), [Rcon[i // 4], 0, 0, 0])
        words.append(xor_words(words[i - 4], temp))

    # Gom 4 word = 1 khóa 16 byte
    round_keys = [sum(words[i:i + 4], []) for i in range(0, 44, 4)]

    for r, k in enumerate(round_keys[1:], 1):
        print(f"K{r} = {''.join(format(x, '02X') for x in k)}")

    return round_keys
