# 1. Khai báo danh sách tai_san chứa giá trị 6 tháng (dùng dấu _ để dễ đọc số)
tai_san = [150_000_000, 162_000_000, 158_000_000, 170_000_000, 175_000_000, 180_000_000]

# 2. Tính toán bằng các hàm built-in
tong_so_thang = len(tai_san)
tai_san_trung_binh = sum(tai_san) / tong_so_thang

tai_san_cao_nhat = max(tai_san)
# Tìm vị trí của giá trị cao nhất và cộng thêm 1 để ra đúng số tháng
thang_cao_nhat = tai_san.index(tai_san_cao_nhat) + 1 

tang_truong = tai_san[-1] - tai_san[0]

# In kết quả ra màn hình (dùng :, để định dạng số có dấu phẩy ngăn cách hàng nghìn cho đẹp)
print(f"Tổng số tháng theo dõi: {tong_so_thang} tháng")
print(f"Giá trị tài sản trung bình hàng tháng: {tai_san_trung_binh:,.0f} VNĐ")
print(f"Tháng có tài sản cao nhất là Tháng {thang_cao_nhat} với giá trị: {tai_san_cao_nhat:,} VNĐ")
print(f"Mức tăng trưởng tài sản từ Tháng 1 đến Tháng 6: {tang_truong:,} VNĐ")