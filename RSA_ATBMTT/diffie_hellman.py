def diffie_hellman():
    print("="*25, "BÀI 1: DIFFIE-HELLMAN", "="*25)

    q = 7879
    a = 3
    xA = 524
    xB = 214

    print("\na) Phía An:")
    yA = pow(a, xA, q)
    print(f"   - yA = {a}^{xA} mod {q} = {yA}")

    print("\nb) Phía Ba:")
    yB = pow(a, xB, q)
    print(f"   - yB = {a}^{xB} mod {q} = {yB}")

    K_An = pow(yB, xA, q)
    K_Ba = pow(yA, xB, q)

    print("\nc) Tính khóa phiên K:")
    print(f"   - K_An = {K_An}")
    print(f"   - K_Ba = {K_Ba}")

    if K_An == K_Ba:
        print("\n=> Khóa phiên chung K được tạo thành công:", K_An)
    else:
        print("\n=> Lỗi: Khóa phiên không khớp.")
