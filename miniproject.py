# Khởi tạo danh sách lưu trữ xe (List of Dictionaries)
# ID tự tăng sẽ bắt đầu từ 1
parking_lot = []
next_id = 1

while True:
    # ----------------------------------------------------
    # PHẦN I: HIỂN THỊ MENU ĐIỀU HƯỚNG
    # ----------------------------------------------------
    print("\n" + "="*40)
    print("HỆ THỐNG QUẢN LÝ BÃI ĐỖ XE THÔNG MINH")
    print("="*40)
    print("1. Check-in (Nhận xe vào)")
    print("2. Báo cáo tồn kho (Danh sách xe trong bãi)")
    print("3. Tìm kiếm xe (Theo biển số)")
    print("4. Check-out (Tính phí & Trả xe)")
    print("5. Thoát chương trình")
    print("-"*40)
    
    # Bẫy lỗi ngoại lệ khi người dùng nhập Menu (Phải là số nguyên)
    try:
        choice = int(input("Chọn chức năng (1-5): "))
    except ValueError:
        print("[ERR-01] Vui lòng nhập một số nguyên từ 1 đến 5!")
        continue # Quay lại đầu vòng lặp Menu

    # ----------------------------------------------------
    # PHẦN II & III: XỬ LÝ NGHIỆP VỤ & RÀNG BUỘC LOGIC
    # ----------------------------------------------------
    
    # CHỨC NĂNG 1: CHECK-IN
    if choice == 1:
        print("\n--- TIẾP NHẬN XE VÀO BÃI ---")
        
        # 1. Nhập và kiểm tra biển số
        while True:
            plate = input("Nhập biển số xe: ").strip().upper()
            if not plate:
                print("Lỗi: Biển số xe không được để trống!")
                continue
            
            # Kiểm tra trùng biển số trong bãi
            is_duplicate = False
            for vehicle in parking_lot:
                if vehicle["plate"] == plate:
                    is_duplicate = True
                    break
            
            if is_duplicate:
                print("[ERR-02] Biển số này hiện đang có trong bãi! Vui lòng kiểm tra lại.")
            else:
                break # Biển số hợp lệ, thoát vòng lặp nhập biển số

        # 2. Nhập và kiểm tra loại xe (Chỉ nhận 1 hoặc 2)
        while True:
            try:
                vehicle_type = int(input("Nhập loại xe (1: Xe máy, 2: Ô tô): "))
                if vehicle_type in [1, 2]:
                    break # Đúng loại xe, thoát vòng lặp
                else:
                    print("Lỗi: Loại xe phải là 1 (Xe máy) hoặc 2 (Ô tô)!")
            except ValueError:
                print("[ERR-03] Vui lòng nhập số nguyên (1 hoặc 2)!")

        # 3. Nhập giờ vào (Bẫy lỗi số nguyên)
        while True:
            try:
                entry_time = int(input("Nhập giờ vào (0 - 23): "))
                if 0 <= entry_time <= 23:
                    break
                else:
                    print("Lỗi: Giờ vào phải nằm trong khoảng từ 0 đến 23!")
            except ValueError:
                print("[ERR-03] Giờ vào phải là một số nguyên!")

        # 4. Lưu thông tin vào Dictionary và thêm vào List
        new_vehicle = {
            "id": next_id,
            "plate": plate,
            "type": vehicle_type,
            "entry_time": entry_time
        }
        parking_lot.append(new_vehicle)
        next_id += 1 # Tăng ID cho xe tiếp theo
        print(f"-> Thêm xe thành công! ID cấp phát: {new_vehicle['id']}")

    # CHỨC NĂNG 2: BÁO CÁO TỒN KHO
    elif choice == 2:
        print("\n--- DANH SÁCH XE TRONG BÃI ---")
        if not parking_lot:
            print("[ERR-05] Hiện tại bãi xe trống!")
        else:
            # Sử dụng f-string căn lề để tạo bảng dữ liệu chuyên nghiệp
            # <5: Căn trái 5 khoảng trống, ^15: Căn giữa 15 khoảng trống
            print(f"{'ID':<5} | {'Biển Số':<12} | {'Loại Xe':<10} | {'Giờ Vào':<8}")
            print("-" * 45)
            for vehicle in parking_lot:
                type_str = "Xe máy" if vehicle["type"] == 1 else "Ô tô"
                print(f"{vehicle['id']:<5} | {vehicle['plate']:<12} | {type_str:<10} | {vehicle['entry_time']:<8}h")

    # CHỨC NĂNG 3: TÌM KIẾM XE
    elif choice == 3:
        print("\n--- TÌM KIẾM XE THEO BIỂN SỐ ---")
        search_plate = input("Nhập biển số cần tìm: ").strip().upper()
        
        found_vehicle = None
        for vehicle in parking_lot:
            if vehicle["plate"] == search_plate:
                found_vehicle = vehicle
                break
        
        if found_vehicle:
            print("-> Đã tìm thấy thông tin xe:")
            print(found_vehicle) # Xuất ra dạng Dictionary như yêu cầu
        else:
            print(f"[ERR-04] Không tìm thấy xe có biển số {search_plate} trong bãi!")

    # CHỨC NĂNG 4: CHECK-OUT (TÍNH PHÍ VÀ XÓA XE)
    elif choice == 4:
        print("\n--- CHECK-OUT (TRẢ XE & TÍNH PHÍ) ---")
        checkout_plate = input("Nhập biển số xe ra: ").strip().upper()
        
        # Tìm xem xe có trong bãi không
        target_vehicle = None
        for vehicle in parking_lot:
            if vehicle["plate"] == checkout_plate:
                target_vehicle = vehicle
                break
        
        if not target_vehicle:
            print(f"[ERR-04] Không tìm thấy xe có biển số {checkout_plate} trong bãi!")
        else:
            # Tiến hành nhập giờ ra và bắt lỗi logic (Giờ ra >= Giờ vào)
            while True:
                try:
                    exit_time = int(input(f"Nhập giờ ra (Giờ vào là {target_vehicle['entry_time']}h): "))
                    if exit_time < target_vehicle['entry_time']:
                        print("Lỗi: Giờ ra không được nhỏ hơn giờ vào! Vui lòng nhập lại.")
                    elif exit_time > 23:
                        print("Lỗi: Giờ ra không vượt quá 23h trong ngày!")
                    else:
                        break # Giờ ra hợp lệ
                except ValueError:
                    print("[ERR-03] Giờ ra phải là một số nguyên!")

            # Tính toán thời gian gửi và chi phí
            duration = exit_time - target_vehicle['entry_time']
            if duration == 0: 
                duration = 1 # Tính tối thiểu 1 giờ nếu vào ra cùng 1 block giờ
                
            # Quy tắc tính phí (Giả định: Xe máy 5k/h, Ô tô 20k/h)
            price_per_hour = 5000 if target_vehicle['type'] == 1 else 20000
            total_fee = duration * price_per_hour
            
            # Hiển thị hóa đơn
            type_str = "Xe máy" if target_vehicle['type'] == 1 else "Ô tô"
            print("\n" + "."*30)
            print("HÓA ĐƠN THANH TOÁN")
            print(f"Biển số: {target_vehicle['plate']} ({type_str})")
            print(f"Thời gian gửi: {duration} giờ ({target_vehicle['entry_time']}h -> {exit_time}h)")
            print(f"Thành tiền: {total_fee:,} VNĐ")
            print("."*30)
            
            # Xóa xe khỏi List bãi xe
            parking_lot.remove(target_vehicle)
            print("-> Đã thanh toán và cho xe xuất bãi thành công!")

    # CHỨC NĂNG 5: THOÁT
    elif choice == 5:
        print("\nCảm ơn bạn đã sử dụng hệ thống! Tạm biệt.")
        break
        
    # Trường hợp nhập số ngoài phạm vi 1-5
    else:
        print("Lỗi: Vui lòng chọn đúng số từ 1 đến 5 trên Menu.")