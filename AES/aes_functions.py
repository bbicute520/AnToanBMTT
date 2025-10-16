# -*- coding: utf-8 -*-
# =========================================
# PHẦN 2: MÃ HÓA CÁC VÒNG TRONG AES-128
# =========================================
from table import Sbox
from key_expansion import key_expansion

def add_round_key(state, round_key):
    """XOR từng byte trong state với khóa con."""
    return [s ^ k for s, k in zip(state, round_key)]

def sub_bytes(state):
    """Thay thế từng byte bằng S-box."""
    return [Sbox[b] for b in state]

def shift_rows(state):
    """Dịch vòng trái các hàng trong state."""
    matrix = [state[i::4] for i in range(4)]
    for i in range(1, 4):
        matrix[i] = matrix[i][i:] + matrix[i][:i]
    return [matrix[i][j] for j in range(4) for i in range(4)]

def xtime(a):
    """Nhân x2 trong trường GF(2^8)."""
    return ((a << 1) ^ 0x1B) & 0xFF if a & 0x80 else (a << 1)

def mix_single_column(col):
    """Trộn 1 cột trong MixColumns."""
    t = col[0] ^ col[1] ^ col[2] ^ col[3]
    u = col[0]
    col[0] ^= t ^ xtime(col[0] ^ col[1])
    col[1] ^= t ^ xtime(col[1] ^ col[2])
    col[2] ^= t ^ xtime(col[2] ^ col[3])
    col[3] ^= t ^ xtime(col[3] ^ u)
    return col

def mix_columns(state):
    """Trộn các cột trong state."""
    for i in range(4):
        col = state[i*4:(i+1)*4]
        mixed = mix_single_column(col)
        state[i*4:(i+1)*4] = mixed
    return state

def aes_encrypt(M, K):
    """Thực hiện mã hóa AES-128 theo đúng 10 vòng."""
    round_keys = key_expansion(K)
    state = list(bytes.fromhex(M))

    print("\n=== PHẦN 2: MÃ HÓA ===")
    state = add_round_key(state, round_keys[0])
    print(f"AddRoundKey (Vòng 0) = {''.join(format(x, '02X') for x in state)}")

    for i in range(1, 10):
        state = sub_bytes(state)
        state = shift_rows(state)
        state = mix_columns(state)
        state = add_round_key(state, round_keys[i])
        print(f"Vòng {i}: {''.join(format(x, '02X') for x in state)}")

    # Vòng 10 (cuối cùng): không MixColumns
    state = sub_bytes(state)
    state = shift_rows(state)
    state = add_round_key(state, round_keys[10])
    print(f"\nCiphertext (C) = {''.join(format(x, '02X') for x in state)}")

    return state
