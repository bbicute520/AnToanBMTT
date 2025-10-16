def extended_gcd(a, b):
    """
    Sử dụng Thuật toán Euclid mở rộng để tìm nghịch đảo modular.
    Trả về (gcd, x, y) sao cho a*x + b*y = gcd.
    """
    if a == 0:
        return (b, 0, 1)
    g, y, x = extended_gcd(b % a, a)
    return (g, x - (b // a) * y, y)

def mod_inverse(e, phi):
    """
    Tìm nghịch đảo modular d của e theo modulo phi.
    (d * e) % phi == 1.
    """
    g, x, _ = extended_gcd(e, phi)
    if g != 1:
        raise Exception(f'Nghịch đảo modular không tồn tại cho e={e} và phi={phi}')
    return x % phi
