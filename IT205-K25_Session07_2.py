transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount_raw = int(parts[2].strip())
status = parts[3].strip().upper()

print("Học viên: ", student_name)
print("Khóa học: ", course_code)
print("Số tiền: ", f"{amount_raw:,} VND")
print("Trạng thái: ", status)


# transaction.strip() không đổi chuỗi gốc: Vì chuỗi trong Python có tính bất biến,
# lệnh chạy xong bị mất do không gán lại vào biến

# Ký tự phân tách thực tế: Dấu gạch đứng |

# transaction.split("-") sai vì: tách bằng dấu gạch ngang -

# Dữ liệu trong parts bị lệch: Lệnh .split("-") không dúng khiến parts chỉ có 1 phần tử chứa chuỗi gốc,
# khi gọi parts[1], parts[2], parts[3] sẽ bị lỗi

# Cần .strip() lại từng phần: Để xóa hết khoảng trắng thừa bao quanh mỗi chữ sau khi tách

# Cần chuyển amount sang số: Vì dữ liệu cắt ra là dạng str, phải ép sang kiểu int mới dùng được tính năng định dạng tiền.
