# Dữ liệu giá đóng cửa 5 phiên gần nhất của mã VNM ban đầu
vnm_prices = [68000, 68500, 0, 69000, 70000]  # Phiên thứ 3 bị lỗi bằng 0

# 1. Áp dụng tính chất Mutability, đính chính giá phiên thứ 3 (index 2) thành 68,200
vnm_prices[2] = 68200
print("1. Sau khi sửa lỗi phiên thứ 3:", vnm_prices)

# 2. Cập nhật lại giá 2 phiên cuối cùng (index 3 và 4) cùng lúc bằng Slicing Assignment
vnm_prices[3:5] = [69500, 71000]  # Có thể dùng vnm_prices[-2:] = [69500, 71000]
print("2. Sau khi cập nhật 2 phiên cuối:", vnm_prices)

# 3. Kiểm tra ngưỡng giá mục tiêu 70,000 với giá phiên cuối cùng
muc_tieu = 70000
gia_phien_cuoi = vnm_prices[-1]

print(f"3. Giá phiên cuối cùng hiện tại: {gia_phien_cuoi:,}")
if gia_phien_cuoi >= muc_tieu:
    print("-> CẢNH BÁO: Giá đã đạt mục tiêu Chốt lời!")
else:
    print("-> TIẾP TỤC NẮM GIỮ")