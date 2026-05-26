"""
1. Phân tích: Input gồm số lượng phiếu (số nguyên) và chuỗi dữ liệu từng phiếu. Output là thông tin chuẩn hóa hoặc cảnh báo lỗi.
2. Giải pháp: Dùng vòng lặp for duyệt theo số lượng phiếu. Dùng split("|") để băm chuỗi. Dùng if/else kết hợp continue để chặn 4 cái bẫy. Dùng strip(), title(), lower(), upper(), replace() để gọt dữ liệu.
3. Thuật toán: Nhập số lượng -> Check <= 0 (Bẫy 1). Mở vòng lặp for -> Nhập chuỗi -> Băm mảng -> Check len mảng != 4 (Bẫy 2) -> Bóc dữ liệu và gọt khoảng trắng -> Check '@' trong email (Bẫy 3) -> Check len(mã) < 5 (Bẫy 4) -> Pass hết thì in báo cáo và ghép chuỗi tạo mã xác nhận.
"""

number_tickets = int(input("Nhập số lượng phiếu cần xử lý: "))

if number_tickets <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    for i in range(number_tickets):
        raw_data = input("\nNhập thông tin phiếu đăng ký: ")
        
        parts = raw_data.split("|")
        
        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue
            
        name = parts[0].strip().title()
        course = parts[1].strip().title()
        student_id = parts[2].strip().upper()
        email = parts[3].strip().lower()
        
        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue
            
        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue
            
        course_code = parts[1].strip().upper().replace(" ", "-")
        confirm_code = f"{student_id}_{course_code}"
        
        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {name}")
        print(f"Khóa học: {course}")
        print(f"Mã học viên: {student_id}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {confirm_code}")