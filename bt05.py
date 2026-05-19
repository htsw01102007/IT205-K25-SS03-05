while True:
    print("\n" + "=" * 50)
    print("   KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI")
    print("=" * 50)
    print("\n[Nhập thông tin nhân viên]")


    employee_id = input("1. Enter Employee ID: ").strip().upper()
    employee_name = input("2. Enter Full Name: ").strip().title()

    while True:
        try:
            current_salary = float(input("3. Enter current Salary in VND (Number > 0): "))
            if current_salary <= 0:
                print("   [!] LỖI: Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!")
            else:
                break 
        except ValueError:
            print("   [!] LỖI: Vui lòng nhập định dạng số hợp lệ!")

    while True:
        try:
            performance_score = float(input("4. Enter Performance Score (1.0 to 5.0): "))
            if performance_score < 1.0 or performance_score > 5.0:
                print("   [!] LỖI: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0!")
            else:
                break 
        except ValueError:
            print("   [!] LỖI: Vui lòng nhập định dạng số hợp lệ!")

    while True:
        try:
            experience_years = int(input("5. Enter Year of Experience (Integer >= 0): "))
            if experience_years < 0:
                print("   [!] LỖI: Năm kinh nghiệm không thể là số âm!")
            else:
                break
        except ValueError:
            print("   [!] LỖI: Vui lòng nhập định dạng số nguyên hợp lệ!")


    print("\n" + "=" * 50)
    print("                  E-PROFILE CẬP NHẬT")
    print("=" * 50)
    print(f"- ID: {employee_id}")
    print(f"- Name: {employee_name}")
    print(f"- Salary: {int(current_salary)} VND") 
    print(f"- KPI Score: {performance_score} / 5.0")
    print(f"- Experience: {experience_years} years")

    print("=" * 50)
    print("                  IT SYSTEM LOG")
    print("=" * 50)
    print(f"{'employee_id':<20} | {type(employee_id)}")
    print(f"{'employee_name':<20} | {type(employee_name)}")
    print(f"{'current_salary':<20} | {type(current_salary)}")
    print(f"{'performance_score':<20} | {type(performance_score)}")
    print(f"{'experience_years':<20} | {type(experience_years)}")
    print("=" * 50)

    continue_choice = input("\nDo you want to enter another employee? (y/n): ").strip().lower()
    
    if continue_choice == 'n':
        print("\nĐang tắt Kiosk... Tạm biệt!")
        break 