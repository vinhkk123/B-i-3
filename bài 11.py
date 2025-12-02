def tinh_lai(P, R, T):
    if P <= 0 or R < 0 or T <= 0:
        print("Giá trị nhập vào không hợp lệ!")
        return
    A = P * ((1 + R / 100) ** T)
    print(f"Số tiền nhận được sau {T} năm là: {A:.2f}")

# Nhập dữ liệu từ bàn phím
try:
    P = float(input("Nhập số tiền gốc (P): "))
    R = float(input("Nhập lãi suất hàng năm (%): "))
    T = float(input("Nhập số năm gửi (T): "))
    tinh_lai(P, R, T)
except ValueError:
    print("Vui lòng nhập số hợp lệ!")
