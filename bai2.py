# Thông tin nhân viên ban đầu
# employee = {
#     "employee_id": "NV001",
#     "full_name": "Nguyễn Văn An",
#     "department": "Python Backend",
#     "status": "probation"
# }

# # Lấy mã nhân viên
# employee_id = employee[0]

# # Lấy họ tên nhân viên
# full_name = employee["name"]

# # Cập nhật trạng thái nhân viên
# employee["employee_status"] = "official"

# # Thêm lương cơ bản
# employee.append("base_salary", 15000000)

# # Xóa phòng ban
# del employee["team"]

# print("Mã nhân viên:", employee_id)
# print("Họ tên nhân viên:", full_name)
# print("Thông tin nhân viên sau xử lý:", employee)

'''
Dictionary employee gồm những key nào?
gồm các key: "employee_id", "full_name", "department", "status"

Vì sao dòng sau gây lỗi?
employee_id = employee[0]
vì truy cập bằng index 0 thay vì dùng key

Dictionary có truy cập phần tử bằng index giống list không?
không

Muốn lấy mã nhân viên "NV001", cần viết lệnh như thế nào?
employee_id = employee["employee_id"]

Vì sao dòng sau gây lỗi?
full_name = employee["name"]
vì key "name" không tồn tại trong dictionary

Key đúng để lấy họ tên nhân viên là gì?
"full_name"

Vì sao dòng sau chưa cập nhật đúng trạng thái nhân viên?
employee["employee_status"] = "official"
vì hệ thống tạo ra một key mới là "employee_status" thay vì cập nhật key "status" đã có

Muốn cập nhật trạng thái nhân viên, cần dùng key nào?
"status"

Vì sao dòng sau gây lỗi?
employee.append("base_salary", 15000000)
vì kiểu dữ liệu dictionary không có phương thức append()

Dictionary có phương thức append() không?
không

Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh như thế nào?
employee["base_salary"] = 15000000

Vì sao dòng sau gây lỗi?
del employee["team"]
vì key "team" không tồn tại trong dictionary

Muốn xóa thông tin phòng ban, cần dùng key nào?
"department"
'''

#sửa code
employee = {
"employee_id": "NV001",
"full_name": "Nguyễn Văn An",
"department": "Python Backend",
"status": "probation"
}

employee_id = employee["employee_id"]
full_name = employee["full_name"]

employee["status"] = "official"
employee["base_salary"] = 15000000
del employee["department"]

print("mã nhân viên:", employee_id)
print("họ tên nhân viên:", full_name)
print("thông tin nhân viên sau xử lý:", employee)