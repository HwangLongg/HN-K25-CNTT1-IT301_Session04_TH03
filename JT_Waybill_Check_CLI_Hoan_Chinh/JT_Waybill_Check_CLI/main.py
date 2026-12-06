"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express. Chạy: python main.py"""
from van_don import make_parcels, normalize, is_valid, check_digit, invalid_codes, receive


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    """Chức năng 1, menu phụ: 1 kiểm tra một mã; 2 tính chữ số kiểm tra cho 9 chữ số đầu."""
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    choice = input("Chọn: ").strip()
    if choice == "1":
        code = normalize(input("Mã vận đơn: "))
        if is_valid(code):
            print(f"Mã {code} hợp lệ.")
        else:
            print(f"Mã {code} sai chữ số kiểm tra.")
    elif choice == "2":
        body = input("9 chữ số đầu: ").strip()
        if len(body) != 9 or not body.isascii() or not body.isdigit():
            raise ValueError("Cần đúng 9 chữ số")
        print(f"Mã đầy đủ: JT{body}{check_digit(body)}")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    parcels = make_parcels()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break
        try:
            if choice == "1":
                check_menu()
            elif choice == "2":
                code_text = input("Mã vận đơn: ")
                name = input("Người nhận: ")
                parcel = receive(parcels, code_text, name)
                print(f"Đã nhận {parcel[0]} cho {parcel[1]}. Có {len(parcels)} đơn.")
            elif choice == "3":
                text = input("Các mã vận đơn (cách nhau bởi dấu phẩy): ")
                codes = [] if text.strip() == "" else text.split(",")
                bad = invalid_codes(codes)
                print(f"Hợp lệ {len(codes) - len(bad)}/{len(codes)} mã.")
                if bad:
                    print("Mã sai: " + ", ".join(bad))
            elif choice == "4":
                if not parcels:
                    print("Chưa có đơn nào.")
                else:
                    for index, parcel in enumerate(parcels, 1):
                        print(f"{index}. {parcel[0]} | {parcel[1]}")
            elif choice == "5":
                print("Đã đóng ca nhận hàng. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            break


if __name__ == "__main__":
    main()
