NHÓM 2 
## INPUT:
*   `K = 17FFCC5ADBF3EA87`
*   `M = E36B4C92DE9AD726`

## OUTPUT:
*   `C = 01A0C50A7FA4CF5A`

## YÊU CẦU:
Thực hiện chi tiết các bài toán từ Bài 1 đến Bài 9, và Bài 11. (Xem thêm yêu cầu phần thực hành)

## PHẦN 1: SINH KHÓA Ki từ khóa K

### 1. Tính hoán vị PC1 đối với khóa K
*   **Input:** `K = 17FFCC5ADBF3EA87`, `PC1` (xem tài liệu mục 3.2 DES)
*   **Output:** `C0 = `, `D0 = `

### 2. Tính các giá trị dịch vòng Ci, Di
*   **Input:** `C0 = ` (kết quả bài 1), `D0 = ` (kết quả bài 1), `si` (xem tài liệu mục 3.2 DES)
*   **Output:** `Ci = `, `Di = `

### 3. Tính khóa Ki cho vòng lặp thứ i
*   **Input:** `Ci = ` (kết quả bài 2), `Di = ` (kết quả bài 2), `PC2` (xem tài liệu mục 3.2 DES)
*   **Output:** `Ki = `

## PHẦN 2: MÃ HÓA

### 4. Tính hoán vị IP đối với bản tin M
*   **Input:** `M = E36B4C92DE9AD726`, `IP` (xem tài liệu mục 3.2 DES)
*   **Output:** `L0 = `, `R0 = `

### CHI TIẾT VÒNG LẶP THỨ NHẤT

### 5. Tính hàm mở rộng nửa phải E[R0]
*   **Input:** `R0 = ` (kết quả bài 4), `E` (xem tài liệu mục 3.2 DES)
*   **Output:** `ER0 = `

### 6. Thực hiện XOR ER0 với khóa K1
*   **Input:** `ER0 = ` (kết quả bài 5), `K1 = ` (kết quả bài 3)
*   **Output:** `A = `

### 7. Thực hiện phép thế S-box đối với B
*   **Input:** `A = ` (kết quả bài 6), 8 bảng `Si, i = 1, 2, ..., 8` (xem tài liệu mục 3.2 DES)
*   **Output:** `B = S(A) = `

### 8. Thực hiện hoán vị P đối với SB
*   **Input:** `B = ` (kết quả bài 7), `P` (xem tài liệu mục 3.2 DES)
*   **Output:** `F = `

### THỰC HIỆN VÒNG LẶP THỨ NHẤT

### 9. Thực hiện vòng lặp thứ nhất
*   **Input:** `L0 = ` (kết quả bài 4), `R0 = ` (kết quả bài 4), `F = ` (kết quả bài 8)
*   **Output:** `L1 = R0 = `, `R1 = L0 ⊕ F = `

### THỰC HIỆN VÒNG LẶP THỨ i, i = 2, 3, ..., 16

### 10. Thực hiện vòng lặp thứ i, i = 2, 3, ..., 16
*   **Input:** `Li-1 = ` (kết quả bài 9 hoặc bài 10), `Ri-1 = ` (kết quả bài 9 hoặc bài 10)
*   **Output:** `Li = Ri-1 = `, `Ri = Li-1 ⊕ f(Ri-1,Ki) = `

### KẾT THÚC VÒNG LẶP THỨ 16

### 11. Thực hiện hoán vị cuối cùng IP-1
*   **Input:** `L16 = ` (kết quả bài 10), `R16 = ` (kết quả bài 10), `IP-1` (xem tài liệu mục 3.2 DES)
*   **Output:** `C = ` (bản mã cần tìm)

### KẾT QUẢ MÃ HÓA
