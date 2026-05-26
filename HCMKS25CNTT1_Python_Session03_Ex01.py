print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")

# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1, 4):

    # Khởi tạo chiếc hộp đựng tổng tiền
    total_budget = 0

    print("Đang xử lý nhân viên số", employee_number)
    # Nhập mức lương
    salary = int(input("  Nhập mức lương (VNĐ): "))

    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    total_budget = total_budget + salary

# # Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
# print("=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")

# Lỗi tại total_budget khai bao bằng 0 trong vòng lặp for vì vậy mỗi lần chạy lại dữ liệu nhập trước đó sẽ mất sạch
# Biến tích lũy (Tổng, Tích, Danh sách chứa...) phải được khởi tạo BÊN NGOÀI và TRƯỚC vòng lặp để nó làm nhiệm vụ "nhặt và giữ" dữ liệu qua từng vòng.
# Nếu đặt BÊN TRONG vòng lặp, nó sẽ biến thành một biến tạm thời bị reset liên tục sau mỗi chu kỳ.
# Sửa code đúng 


print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")

# Khởi tạo chiếc hộp đựng tổng tiền
total_budget = 0
# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1, 4):
    print("Đang xử lý nhân viên số", employee_number)
    # Nhập mức lương
    salary = int(input("  Nhập mức lương (VNĐ): "))

    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print("=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")