# Các biến đầu vào: age, systolic_blood_pressure, blood_sugar
# Kiểu dữ liệu: int
# Đầu ra mong đợi: In ra các thông báo

# So sánh: 
# Tiêu chí                          Điều kiện lồng nhau                                     Điều kiện gộp
# Độ ngắn gọn                       Dài                                                     Ngắn gọn
# Độ phức tạp                       Nhiều cấp thụt lề                                       Ít thụt lề
# Trải nghiệm người dùng            Có thể kiểm tra từng bước và báo lỗi chi tiết           Xử lí nhanh nhưng khó biết điều kiện nào sai


age = int(input('Nhập tuổi: '))
systolic_blood_pressure = int(input('Nhập huyết áp tâm thu: '))
blood_sugar = int(input('Nhập đường huyết: '))

if age < 0 or systolic_blood_pressure < 0 or blood_sugar < 0:
    print('Dữ liệu không hợp lệ')
elif age < 75 and (systolic_blood_pressure >= 90 and systolic_blood_pressure <= 140) and blood_sugar < 150:
    print('ĐỦ ĐIỀU KIỆN PHẪU THUẬT')
else:
    print('TỪ CHỐI PHẪU THUẬT')