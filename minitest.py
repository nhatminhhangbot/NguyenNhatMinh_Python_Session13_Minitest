parking_lot = []
id = 1

while True:
    print("\n=============================================")
    print("        QUẢN LÝ BÃI XE - SMART PARKING")
    print("=============================================")
    print("   1. Thêm xe mới vào bãi")
    print("   2. Hiển thị danh sách xe trong bãi")
    print("   3. Tìm kiếm xe trong mã (id)")
    print("   4. Xóa xe khỏi bãi (khi xe ra)")
    print("   5. Thoát chương trình")
    print("=============================================")
    choice = input("Nhập lựa chọn của bạn (1-5): ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ. Vui lòng nhập một số nguyên từ 1 đến 5.")
        continue
    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")
        continue

    if choice == 1:
        while True:
            vehicle_type = input("Nhập loại xe (1: Xe máy, 2: Ô tô): ").strip()
            if vehicle_type == "":
                print("Loại xe không được để trống!")
                continue
            else:
                if vehicle_type.isdigit():
                    vehicle_type = int(vehicle_type)
                    break
       
        while True:
            vehicle_owner = input("Nhập chủ xe: ").strip()
            if vehicle_owner == "":
                print("Chủ xe không được để trống!")
                continue
            else:
                break
        
        new_vehicle = {
            "id": id,
            "type": vehicle_type,
            "owner": vehicle_owner
        }
        parking_lot.append(new_vehicle)
        print("Thêm xe mới thành công!")
        id += 1
    elif choice == 2:
        if len(parking_lot) == 0:
            print("Bãi xe hiện đang trống!")
        else:
            print(f"{"ID":<6} | {"Loại xe":<15} | {"Chủ xe":<10}")
            print("-" * 40)
            for vehicle in parking_lot:
                if vehicle["type"] == 1:
                    type_name = "Xe máy"
                else:
                    type_name = "Ô tô"
                print(f"{vehicle["id"]:<6} | {type_name:<15} | {vehicle["owner"]:<10}")
    elif choice == 3:
        vehicle_id = input("Nhập id xe cần tìm: ").strip()

        if vehicle_id.isdigit():
            vehicle_id = int(vehicle_id)

        find = None
        for vehicle in parking_lot:
            if vehicle["id"] == vehicle_id:
                find = vehicle
                break

        if find is None:
            print(f"Không tìm thấy xe có ID {vehicle_id}!")
        else:
            print(f"Thông tin chi tiết: {find}")
    elif choice == 4:
        vehicle_id = input("Nhập id xe cần xóa: ").strip()

        if vehicle_id.isdigit():
            vehicle_id = int(vehicle_id)

        find = None
        for vehicle in parking_lot:
            if vehicle["id"] == vehicle_id:
                find = vehicle
                break

        if find is None:
            print(f"Không tìm thấy xe để xóa!")
        else:
            delete_id = find["id"]
            parking_lot.remove(find)
            print(f"Đã xóa xe ID {delete_id} thành công!")
    elif choice == 5:
        print("Đã thoát chương trình. Tạm biệt!")
        break