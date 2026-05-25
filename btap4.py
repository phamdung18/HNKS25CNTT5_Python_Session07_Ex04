'''Input
Người dùng nhập:
Số lượng phiếu đăng ký
Chuỗi thông tin đăng ký
Output
===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====
Học viên: Nguyen Van A
Khóa học: Python Basic
Mã học viên: RK-001
Email: student01@gmail.com
Mã xác nhận: RK-001_PYTHON-BASIC'''

'''giải pháp
Nhập số lượng phiếu dùng registration_count = int(input()) nếu <= 0 -> kết thúc chương trình
Nhập chuỗi đăng ký raw_registration = input()
Tách dữ liệu parts = raw_registration.split("|") nếu số phần khác 4 -> báo lỗi
Chuẩn hóa dữ liệu
    Họ tên student_name.strip().title()
    Khóa học course_name.strip().title()
    Mã học viên student_code.strip().upper()
    Email email.strip().lower()
Kiểm tra dữ liệu
Email hợp lệ if "@" not in email:
Độ dài mã học viên if len(student_code) < 5:
Tạo mã xác nhận course_name.upper().replace(" ", "-")'''


registration_count = int(input("Nhập số lượng phiếu đăng ký: "))
if registration_count <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    for i in range(registration_count):
        print(f"\nPhiếu đăng ký {i + 1}")
        raw_registration = input(
            "Nhập thông tin đăng ký (Họ tên | Khóa học | Mã HV | Email): "
        )
        parts = raw_registration.split("|")
        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue
        student_name = parts[0].strip().title()
        course_name = parts[1].strip().title()
        student_code = parts[2].strip().upper()
        email = parts[3].strip().lower()
        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue
        if len(student_code) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue
        confirmation_code = (
            student_code + "_" +
            course_name.upper().replace(" ", "-")
        )
        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {student_name}")
        print(f"Khóa học: {course_name}")
        print(f"Mã học viên: {student_code}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {confirmation_code}")
