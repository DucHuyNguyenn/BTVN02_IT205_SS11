# 1. Dictionary employee gồm những key nào?
# => employee_id, full_name, department, status

# 2. Vì sao dòng sau gây lỗi?
# employee_id = employee[0]
# => Dictionary truy cập bằng key, không truy cập bằng index.
# => Key 0 không tồn tại nên báo lỗi KeyError.

# 3. Dictionary có truy cập phần tử bằng index giống list không?
# => Không.

# 4. Muốn lấy mã nhân viên "NV001", cần viết lệnh như thế nào?
# => employee["employee_id"]

# 5. Vì sao dòng sau gây lỗi?
# full_name = employee["name"]
# => Dictionary không có key "name".

# 6. Key đúng để lấy họ tên nhân viên là gì?
# => "full_name"

# 7. Vì sao dòng sau chưa cập nhật đúng trạng thái nhân viên?
# employee["employee_status"] = "official"
# => Dòng này tạo thêm key mới "employee_status".
# => Không cập nhật giá trị của key "status" hiện có.

# 8. Muốn cập nhật trạng thái nhân viên, cần dùng key nào?
# => "status"

# 9. Vì sao dòng sau gây lỗi?
# employee.append("base_salary", 15000000)
# => Dictionary không có phương thức append().

# 10. Dictionary có phương thức append() không?
# => Không.

# 11. Muốn thêm lương cơ bản base_salary bằng 15000000 cần viết thế nào?
# => employee["base_salary"] = 15000000

# 12. Vì sao dòng sau gây lỗi?
# del employee["team"]
# => Key "team" không tồn tại trong dictionary.

# 13. Muốn xóa thông tin phòng ban cần dùng key nào?
# => "department"

# =========================
# Chương trình sau khi sửa
# =========================

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee["employee_id"]

# Lấy họ tên nhân viên
full_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee["base_salary"] = 15000000

# Xóa phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)