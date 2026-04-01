class RailFenceCipher:
    def __init__(self):
        pass

    def rail_fence_encrypt(self, plain_text, num_rails):
        rails = [[] for _ in range(num_rails)]
        rail_index = 0
        direction = 1  # 1: down, -1: up 

        for char in plain_text:
            rails[rail_index].append(char)
            if rail_index == 0:
                direction = 1
            elif rail_index == num_rails - 1:
                direction = -1
            rail_index += direction 
        cipher_text = "".join("".join(rail) for rail in rails)
        return cipher_text

    def rail_fence_decrypt(self, cipher_text, num_rails):
        rail_lengths = [0] * num_rails
        rail_index = 0
        direction = 1

        for _ in range(len(cipher_text)):
            rail_lengths[rail_index] += 1 
            if rail_index == 0:
                direction = 1
            elif rail_index == num_rails - 1:
                direction = -1
            rail_index += direction 
        rails = []
        start = 0
        for length in rail_lengths:
            rails.append(cipher_text[start:start + length])
            start += length 

        plain_text = ""
        rail_index = 0
        direction = 1

        rails = [list(rail) for rail in rails]

        for _ in range(len(cipher_text)):
            plain_text += rails[rail_index][0] 
            rails[rail_index] = rails[rail_index][1:] 
            if rail_index == 0:
                direction = 1
            elif rail_index == num_rails - 1:
                direction = -1
            rail_index += direction 

        return plain_text 
if __name__ == "__main__":
    # 1. Khởi tạo đối tượng từ class RailFenceCipher
    cipher = RailFenceCipher()

    # 2. Nhập dữ liệu từ bàn phím (hoặc gán cứng để test)
    text = input("Nhập chuỗi cần mã hóa: ")
    rails = int(input("Nhập số hàng (rails): "))

    # 3. Thực hiện mã hóa
    encrypted = cipher.rail_fence_encrypt(text, rails)
    print(f"\n=> Văn bản đã mã hóa: {encrypted}")

    # 4. Thực hiện giải mã để kiểm tra lại
    decrypted = cipher.rail_fence_decrypt(encrypted, rails)
    print(f"=> Văn bản sau khi giải mã: {decrypted}")