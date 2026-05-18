# - Dữ liệu đầu vào (Input): Mọi dữ liệu nhập từ input() ban đầu đều là String (Chuỗi ký tự). 
# Ví dụ: nhập 37.5 thì máy hiểu là "37.5", nhập 80 máy hiểu là "80".
# - Dữ liệu đầu ra mong muốn (Output): * Nhiệt độ: Phải là Float (Số thực) để thể hiện được 
# độ chính xác thập phân.
# Nhịp tim: Phải là Int (Số nguyên) vì nhịp tim không có đơn vị lẻ.

patient_id = input("Nhập mã bệnh nhân: ")
temperature = float(input("Nhập nhiệt độ cơ thể: "))  
heart_rate = int(input("Nhập nhịp tim: "))           

print("\n---- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ----")
print(f"Mã bệnh nhân: {patient_id}")
print(f"Nhiệt độ cơ thể: {temperature} độ C")
print(f" => Kiểu dữ liệu hệ thống ghi nhận: {type(temperature)}")
print(f"Nhịp tim: {heart_rate} nhịp/phút")
print(f" => Kiểu dữ liệu hệ thống ghi nhận: {type(heart_rate)}")
print("----------------------------------------------------------")
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối.")