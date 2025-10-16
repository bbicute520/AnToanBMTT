
from tables import E, S_BOX, P
from bit_operations import permute, xor
from conversion import bin_to_int, int_to_bin

def f_function(right_half, key):
    """Thực hiện hàm f trong DES."""
    # Mở rộng E
    expanded_right_half = permute(right_half, E)
    
    # XOR với khóa
    xored = xor(expanded_right_half, key)
    
    # Thay thế S-box
    s_box_output = ""
    for i in range(8):
        block = xored[i*6:(i+1)*6]
        row = bin_to_int(block[0] + block[5])
        col = bin_to_int(block[1:5])
        s_box_output += int_to_bin(S_BOX[i][row][col], 4)
        
    # Hoán vị P
    f_result = permute(s_box_output, P)
    
    return expanded_right_half, xored, s_box_output, f_result
