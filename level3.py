orders = ["GE001", "GE002", "GE003"]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn: ")
    
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
    
    choice = int(choice)
    
    if choice == 1:
        if len(orders) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for i in range(len(orders)):
                print(f"{i+1}. {orders[i]}")
    
    elif choice == 2:
        raw_code = input("Nhập mã đơn hàng mới: ")
        code = raw_code.strip().upper()
        orders.append(code)
        print(f"Đã thêm đơn hàng {code}")
    
    elif choice == 3:
        raw_code = input("Nhập mã đơn hàng cần xóa: ")
        code = raw_code.strip().upper()
        if code in orders:
            orders.remove(code)
            print(f"Đã xóa đơn hàng {code}")
        else:
            print("Không tìm thấy mã đơn hàng cần xóa!")
    
    elif choice == 4:
        print("Thoát chương trình.")
        break
    
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")