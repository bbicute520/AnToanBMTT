# -*- coding: utf-8 -*-
# ===================================
# CHƯƠNG TRÌNH CHÍNH GỌI AES-128
# ===================================
from aes_functions import aes_encrypt

if __name__ == "__main__":
    M = "B104AADD3AC293DF787EFD2CF8065925"
    K = "C281B1763B140EF7AB12EB2745F1F59F"

    aes_encrypt(M, K)
