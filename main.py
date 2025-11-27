import secrets
import sys

sys.set_int_max_str_digits(10000)

class RSAImplementation:
    def __init__(self):
        pass

    # ---------------------------------------------------------
    # PHẦN 1: CÁC HÀM TOÁN HỌC CƠ BẢN (TỰ HIỆN THỰC)
    # ---------------------------------------------------------

    def gcd_custom(self, a, b):
        while b != 0:
            a, b = b, a % b
        return a 


    def power_mod(self, base, exp, mod):
        result = 1;
        base = base % mod;
        while exp > 0:
            if exp % 2 == 1:
                result = result * base % mod;
            exp = exp // 2;
            base = base ** 2 % mod;
        return result;


    def extended_gcd(self, a, b):
        x0, y0, x1, y1 = 1, 0, 0, 1

        while b != 0:
            q = a // b
            a, b = b, a % b
            x0, x1 = x1, x0 - q * x1
            y0, y1 = y1, y0 - q * y1

        return a, x0, y0

    def mod_inverse(self, e, phi):
        gcd, x, y = self.extended_gcd(e, phi)
        if gcd != 1:
            raise Exception("Khong co nghich dao cho {e} mod {phi}")
        return x % phi;
    # ---------------------------------------------------------
    # PHẦN 2: KIỂM TRA SỐ NGUYÊN TỐ & TẠO SỐ LỚN
    # ---------------------------------------------------------

    def miller_rabin_test(self, n, k=40):
        if n == 2 or n == 3: return True
        if n % 2 == 0 or n < 2: return False

        # Viết n-1 dưới dạng 2^r * d
        r, d = 0, n - 1
        while d % 2 == 0:
            r += 1
            d //= 2

        # Thực hiện k vòng kiểm tra
        for _ in range(k):
            a = secrets.randbelow(n - 4) + 2  # Chọn ngẫu nhiên a trong [2, n-2]
            x = self.power_mod(a, d, n)
            
            if x == 1 or x == n - 1:
                continue
            
            for _ in range(r - 1):
                x = self.power_mod(x, 2, n)
                if x == n - 1:
                    break
            else:
                return False # Hợp số
        return True
        

    def generate_large_prime(self, bits):
        while True:
            candidate = secrets.randbits(bits)
            candidate |= (1 << (bits - 1)) | 1 
            
            if self.miller_rabin_test(candidate):
                return candidate
        
    # ---------------------------------------------------------
    # PHẦN 3: CÁC CHỨC NĂNG RSA CHÍNH (THEO YÊU CẦU ĐỀ BÀI)
    # ---------------------------------------------------------

    def calculate_private_key(self, e, p, q):
        phi = (p - 1) * (q - 1)
        d = self.mod_inverse(e, phi)
        return d
       

    def generate_keypair(self, bits=512):
        print(f"-> Đang tìm số nguyên tố p ({bits} bits)...")
        p = self.generate_large_prime(bits)
        
        print(f"-> Đang tìm số nguyên tố q ({bits} bits)...")
        q = self.generate_large_prime(bits)

        while p == q:
            q = self.generate_large_prime(bits)

        n = p * q
        phi = (p - 1) * (q - 1)

        e = 65537
        while self.gcd_custom(e, phi) != 1:
            e = secrets.randbelow(phi - 1) + 2

        d = self.calculate_private_key(e, p, q)
        return ((e, n), (d, n))
        

    def encrypt(self, message_int, e, n):
        if message_int >= n:
            raise Exception("Thông điệp quá lớn so với module n!")
        return self.power_mod(message_int, e, n)
        

    def decrypt(self, ciphertext_int, d, n):
        return self.power_mod(ciphertext_int, d, n)
        

    # Hàm phụ trợ để chuyển chuỗi thành số và ngược lại
    def text_to_int(self, text):
        return int.from_bytes(text.encode('utf-8'), 'big')
    def int_to_text(self, number):
        num_bytes = (number.bit_length() + 7) // 8
        return number.to_bytes(num_bytes, 'big').decode('utf-8')
        

# ---------------------------------------------------------
# CHẠY THỬ CHƯƠNG TRÌNH
# ---------------------------------------------------------
if __name__ == "__main__":
    rsa = RSAImplementation()
    
    print("--- BẮT ĐẦU TẠO KHÓA RSA ---")
    # Tạo bộ khóa với số nguyên tố 512 bits (n sẽ khoảng 1024 bits)
    public_key, private_key = rsa.generate_keypair(bits=512)
    
    e, n = public_key
    d, _ = private_key
    
    print("\n--- THÔNG TIN KHÓA ---")
    print(f"Public Key (e): {e}")
    print(f"Private Key (d): {d} ... (ẩn bớt vì quá dài)")
    print(f"Modulus (n) length: {n.bit_length()} bits")
    
    # Thông điệp cần mã hóa
    message = "Xin chào, đây là bài tập lớn số 3 môn An toàn thông tin!"
    print(f"\n--- QUÁ TRÌNH MÃ HÓA/GIẢI MÃ ---")
    print(f"Thông điệp gốc: {message}")
    
    # 1. Chuyển chuỗi sang số lớn
    msg_int = rsa.text_to_int(message)
    print(f"Chuyển sang số nguyên: {msg_int}")
    
    # 2. Mã hóa
    encrypted_msg = rsa.encrypt(msg_int, e, n)
    print(f"Bản mã (Ciphertext): {encrypted_msg}")
    
    # 3. Giải mã
    decrypted_int = rsa.decrypt(encrypted_msg, d, n)
    print(f"Giải mã về số nguyên: {decrypted_int}")
    
    # 4. Chuyển số lớn về chuỗi
    decrypted_msg = rsa.int_to_text(decrypted_int)
    print(f"Thông điệp sau giải mã: {decrypted_msg}")
    
    # Kiểm tra tính đúng đắn
    if message == decrypted_msg:
        print("\n[SUCESS] Giải mã thành công!")
    else:
        print("\n[FAIL] Giải mã thất bại!")