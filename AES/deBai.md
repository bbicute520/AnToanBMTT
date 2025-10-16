BÀI TẬP NHÓM 2 
NỘI DUNG MÃ HÓA BÀI TẬP AES-128  
THAM KHẢO NỘI DUNG THỰC HÀNH 
## INPUT:
*   `M = B104AADD3AC293DF787EFD2CF8065925`
*   `K = C281B1763B140EF7AB12EB2745F1F59F`

## OUTPUT:
*   `C = `

## PHẦN 1: SINH 10 KHÓA Ki từ khóa K (input), i = 1, 2, ..., 10. (Mục 5.4)

### 1. Chia khóa K (128 bit) thành 4 word (32 bit)
*   **Input:** `K = C281B1763B140EF7AB12EB2745F1F59F`
*   **Output:** `w0 = `, `w1 = `, `w2 = `, `w3 = `

### 2. Dịch vòng trái 1 byte đối với w3 (32 bit)
*   **Input:** `w3 = ` (kết quả bài 1)
*   **Output:** `rw = RotWord(w3) = `

### 3. Thay thế từng byte trong rw bằng bảng S-box SubWord
*   **Input:** `rw = ` (kết quả bài 2), `Sbox` (tài liệu mục 5.3, Table 5.2, trang 157)
*   **Output:** `sw = SubWord(rw) = `

### 4. sw XORbit với Rcon[j]
*   **Input:** `sw = ` (kết quả bài 3), `RC[i]` (xem tài liệu mục 5.4 Key Expansion)
*   **Output:** `xcsw = XorRcon(sw, RC[i]) = `

### 5. Tính khóa K1 = (w4, w5, w6, w7)
*   **Input:** `xcsw = ` (kết quả bài 4), `w0 = `, `w1 = `, `w2 = `, `w3 = ` (kết quả bài 1)
*   **Output:** 
*   `w4 = XORbit(xcsw, w0) = `
*   `w5 = XORbit(w4, w1) = `
*   `w6 = XORbit(w5, w2) = `
*   `w7 = XORbit(w6, w3) = `

LẶP LẠI từ Bài 2 đến Bài 5 để tạo các khóa K2, K3, ..., K10

## PHẦN 2: MÃ HÓA (mục 5.2, sơ đồ hình 5.3)

### 6. Tính kết quả AddRoundKey (tài liệu mục 5.3, trang 165)
*   **Input:** `M = B104AADD3AC293DF787EFD2CF8065925`,
`K = C281B1763B140EF7AB12EB2745F1F59F`
*   **Output:** `state = AddRoundKey(M, K) = `

### ======================== VÒNG LẶP THỨ i, i = 1, 2, ..., 9 ===========

### 7. Thay thế từng byte trong state bằng bảng S-box SubByte (tài liệu mục 5.3, trang 156)
*   **Input:** `state = ` (kết quả bài 6 cho lần lặp 1 hoặc kết quả bài 10 cho lần lặp kế tiếp), `Sbox` (tài liệu mục 5.3, Table 5.2, trang 157)
*   **Output:** `state = SubByte (state) = `

### 8. Dịch vòng trái các byte trong state ShiftRows (tài liệu mục 5.3, trang 161)
*   **Input:** `state = ` (kết quả bài 7)
*   **Output:** `state = ShiftRows (state) = `

### 9. Trộn các byte trong state MixColumns (tài liệu mục 5.3, trang 162)
*   **Input:** `state = ` (kết quả bài 8)
*   **Output:** `state = MixColumns (state) = `

### 10. Dịch vòng trái các byte trong state AddRoundKey (tài liệu mục 5.3, trang 165)
*   **Input:** `state = ` (kết quả bài 9), `Ki = ` (kết quả bài 5)
*   **Output:** `state = AddRoundKey (state, Ki) = `

### ===================== VÒNG LẶP THỨ 10 ===========

### 11. Vòng lặp cuối (lần lặp 10) (tài liệu mục 5.3, trang 165)
*   **Input:** `state = ` (kết quả bài 10), `K10 = ` (kết quả bài 5)
*   **Output:** `C = state = AddRoundKey (ShiftRows(SubByte (state)), K10) = `
