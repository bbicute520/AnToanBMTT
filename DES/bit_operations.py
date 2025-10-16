def permute(bit_string, table):
    """Thực hiện hoán vị trên một chuỗi bit."""
    return "".join(bit_string[i] for i in table)

def xor(bin_str1, bin_str2):
    """Thực hiện phép XOR trên hai chuỗi bit."""
    return "".join('1' if a != b else '0' for a, b in zip(bin_str1, bin_str2))

def left_circular_shift(bit_string, n):
    """Dịch vòng trái n bit."""
    return bit_string[n:] + bit_string[:n]
