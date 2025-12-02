import math

def tinh_hinh_tron(R):
    if R <= 0:
        print("Bán kính không hợp lệ! Phải lớn hơn 0.")
        return
    chu_vi = 2 * math.pi * R
    dien_tich = math.pi * R * R
    print(f"Chu vi hình tròn: {chu_vi:.2f}")
    print(f"Diện tích hình tròn: {dien_tich:.2f}")

# Nhập bán kính từ người dùng
try:
    R = float(input("Nhập bán kính hình tròn: "))
    tinh_hinh_tron(R)
except ValueError:
    print("Vui lòng nhập một số hợp lệ!")
