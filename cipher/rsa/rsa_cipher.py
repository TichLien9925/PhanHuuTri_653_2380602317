import rsa, os

if not os.path.exists('cipher/rsa/keys'):
    os.makedirs('cipher/rsa/keys')

class RSACipher:
    def __init__(self):
        pass

    def generate_keys(self):
        (public_key, private_key) = rsa.newkeys(1024)
        with open('cipher/rsa/keys/publicKey.pem', 'wb') as p:
            p.write(public_key.save_pkcs1('PEM'))
        with open('cipher/rsa/keys/privateKey.pem', 'wb') as p:
            p.write(private_key.save_pkcs1('PEM'))

    def load_keys(self):
        with open('cipher/rsa/keys/publicKey.pem', 'rb') as p:
            public_key = rsa.PublicKey.load_pkcs1(p.read())
        with open('cipher/rsa/keys/privateKey.pem', 'rb') as p:
            private_key = rsa.PrivateKey.load_pkcs1(p.read())
        return private_key, public_key

    def encrypt(self, message, key):
        return rsa.encrypt(message.encode('ascii'), key)

    def decrypt(self, ciphertext, key):
        try:
            return rsa.decrypt(ciphertext, key).decode('ascii')
        except:
            return False

    def sign(self, message, key):
        return rsa.sign(message.encode('ascii'), key, 'SHA-256')

    def verify(self, message, signature, key):
        try:
            return rsa.verify(message.encode('ascii'), signature, key) == 'SHA-256'
        except:
            return False
def main():
    cipher = RSACipher()

    # 1. Kiểm tra nếu chưa có khóa thì tạo mới
    if not os.path.exists('cipher/rsa/keys/publicKey.pem'):
        cipher.generate_keys()

    # 2. Tải cặp khóa lên
    private_key, public_key = cipher.load_keys()
    print("--- Hệ thống RSA đã sẵn sàng ---")

    # 3. Nhập dữ liệu thử nghiệm
    message = input("\nNhập thông điệp bạn muốn bảo mật: ")

    # --- THỬ NGHIỆM MÃ HÓA ---
    print("\nĐang mã hóa bằng Public Key...")
    ciphertext = cipher.encrypt(message, public_key)
    print(f"ản mã: {ciphertext.hex()[:60]}...")

    print("\nĐang giải mã bằng Private Key...")
    decrypted_text = cipher.decrypt(ciphertext, private_key)
    if decrypted_text:
        print(f"Kết quả giải mã: {decrypted_text}")
    else:
        print("Lỗi: Không thể giải mã!")

    print("\nĐang ký tên thông điệp bằng Private Key...")
    signature = cipher.sign(message, private_key)
    print(f"Chữ ký số (hex): {signature.hex()[:60]}...")

    print("\nĐang xác thực chữ ký bằng Public Key...")
    is_valid = cipher.verify(message, signature, public_key)
    if is_valid:
        print("XÁC THỰC THÀNH CÔNG: Thông điệp nguyên vẹn và đúng nguồn gốc.")
    else:
        print("CẢNH BÁO: Chữ ký không hợp lệ!")

if __name__ == "__main__":
    main()