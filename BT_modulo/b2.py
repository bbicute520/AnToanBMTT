 # 2. TÌM NGHỊCH ĐẢO 𝒙 = 𝒂^−𝟏 𝒎𝒐𝒅 𝒏 THEO ĐỊNH NGHĨA VÀ THUẬT TOÁN EUCLID – MỞ RỘNG
# Input: a = 2656; n = 5741
# Tìm Output: x = 

def search_reverse(a,n) :
    a1,a2,a3 = 1,0,n
    b1,b2,b3 = 0,1,a
    while 1:
        if(b3 == 1) :
            break
        else :
            q = a3 // b3;
            t1 = a1 - q * b1
            t2 = a2 - q * b2
            t3 = a3 - q * b3
            
            a1, a2, a3 = b1, b2, b3
            b1, b2, b3 = t1, t2, t3
        
    return b2

a,n = 2656,5741

search_reverse(a,n)
b = search_reverse(a,n)
print(f"Nghịch đảo là {b}")