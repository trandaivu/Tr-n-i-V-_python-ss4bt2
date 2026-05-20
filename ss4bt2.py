# Khởi tạo biến tổng doanh thu
total_revenue = 0

# Khởi tạo biến đếm số ngày đạt mục tiêu
target_days = 0

# Vòng lặp nhập doanh thu 7 ngày
for day in range(1, 8):

    # Nhập doanh thu từng ngày
    revenue = int(input(f"Nhập doanh thu Ngày {day}: "))

    # Cộng dồn doanh thu
    total_revenue += revenue

    # Kiểm tra doanh thu đạt từ 5,000,000 VND trở lên
    if revenue >= 5000000:
        target_days += 1

# Tính doanh thu trung bình mỗi ngày
average_revenue = total_revenue / 7

# Hiển thị kết quả
print("\n--- BAO CAO DOANH THU TUAN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {total_revenue} VND")
print(f"Doanh thu trung bình mỗi ngày: {average_revenue} VND")
print(f"Số ngày đạt doanh thu mục tiêu (5,000,000 VND): {target_days} ngày")