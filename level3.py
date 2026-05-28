danh_sach = ["GE001", "GE002", "GE003"]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    
    lua_chon = int(input("Chọn chức năng (1-4): "))

    match lua_chon:
        case 1:
            if len(danh_sach) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for i in range(len(danh_sach)):
                    print(f"{i+1}. {danh_sach[i]}")
        
        case 2:
            ma_moi = input("Nhập mã đơn hàng mới: ").strip().upper()
            danh_sach.append(ma_moi)
            print(f"Đã thêm đơn hàng {ma_moi} thành công!")
        
        case 3:
            ma_xoa = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
            tim_thay = False
            for i in range(len(danh_sach)):
                if danh_sach[i] == ma_xoa:
                    danh_sach.pop(i)
                    print(f"Đã xóa đơn hàng {ma_xoa} thành công!")
                    tim_thay = True
                    break
            if not tim_thay:
                print("Không tìm thấy mã đơn hàng cần xóa!")
        
        case 4:
            print("Thoát chương trình.")
            break
        
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
