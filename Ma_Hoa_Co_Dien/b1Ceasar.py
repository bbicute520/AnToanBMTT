def caesar_encrypt(text: str, k: int) -> str:       
    result = []                                       
    for ch in text:                                   
        if ch.isalpha():                              
            base = ord('A') if ch.isupper() else ord('a')  
            offset = (ord(ch) - base + k) % 26         
            result.append(chr(base + offset))          
        else:
            result.append(ch)                         
    return ''.join(result)           


if __name__ == "__main__":                          
    M = "AWOMANGIVESANDFO"                           
    K = 11                                            
    C = caesar_encrypt(M, K)                          
    print(f"M = {M}")                                  
    print(f"K = {K}")                              
    print(f"C = {C}")                                  
