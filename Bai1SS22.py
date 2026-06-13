import logging


def show_devices(devices):
    """Hiển thị danh sách thiết bị"""

    if not devices:
        print("HỆ THỐNG CHƯA CÓ THIẾT BỊ NÀO!")
        return

    print("\n{:<8} {:<25} {:<12} {:<12} {:<12}".format(
        "ID", "LOCATION", "OLD", "NEW", "STATUS"
    ))

    print("-" * 75)

    for device in devices:
        print("{:<8} {:<25} {:<12} {:<12} {:<12}".format(
            device["id"],
            device["location"],
            device["old_index"],
            device["new_index"],
            device["status"]
        ))


def find_device_by_id(devices, device_id):
    """Tìm thiết bị theo mã"""

    for device in devices:
        if device["id"] == device_id:
            return device

    return None


def input_non_negative_number(message):
    """Nhập số >= 0"""

    while True:
        try:
            value = float(input(message))

            if value < 0:
                print("Giá trị phải >= 0. Vui lòng nhập lại!")
                continue

            return value

        except ValueError:
            print("Dữ liệu không hợp lệ. Vui lòng nhập số!")


def update_indices(devices):
    """Cập nhật chỉ số điện"""

    device_id = input("Nhập mã thiết bị: ").strip()

    device = find_device_by_id(devices, device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy mã thiết bị!")
        return

    old_index = input_non_negative_number(
        "Nhập chỉ số cũ: "
    )

    while True:
        new_index = input_non_negative_number(
            "Nhập chỉ số mới: "
        )

        if new_index < old_index:
            print("ERR-E02: Chỉ số mới không được nhỏ hơn chỉ số cũ!")
            continue

        break

    device["old_index"] = old_index
    device["new_index"] = new_index

    logging.info(
        f"Cập nhật chỉ số thành công cho thiết bị {device_id}"
    )

    print("Cập nhật chỉ số thành công!")


def activate_overload_warning(devices):
    """Kích hoạt cảnh báo quá tải"""

    device_id = input("Nhập mã thiết bị: ").strip()

    device = find_device_by_id(devices, device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy mã thiết bị!")
        return

    if device["status"] == "Overload":
        print("ERR-E04: Thiết bị đã ở trạng thái Overload!")
        return

    consumption = (
        device["new_index"] - device["old_index"]
    )

    if consumption > 5000:
        device["status"] = "Overload"

        logging.warning(
            f"Thiết bị {device_id} vượt ngưỡng tiêu thụ "
            f"({consumption} kWh)"
        )

        print("Đã kích hoạt trạng thái Overload!")
    else:
        print("Thiết bị chưa vượt ngưỡng 5000 kWh.")


def calculate_energy_financials(devices):
    """
    Trả về:
    (
        total_consumption,
        discount_percent,
        final_cost
    )
    """

    total_consumption = 0

    for device in devices:
        total_consumption += (
            device["new_index"]
            - device["old_index"]
        )

    base_cost = total_consumption * 3000

    discount_percent = 0

    if total_consumption >= 50000:
        discount_percent = 3

    final_cost = base_cost * (
        1 - discount_percent / 100
    )

    return (
        total_consumption,
        discount_percent,
        final_cost
    )


def show_financial_report(devices):
    """Hiển thị báo cáo tài chính"""

    total_kwh, discount, total_cost = (
        calculate_energy_financials(devices)
    )

    print("\n===== BÁO CÁO NĂNG LƯỢNG =====")
    print(f"Tổng điện tiêu thụ: {total_kwh:,.0f} kWh")
    print(f"Chiết khấu áp dụng: {discount}%")
    print(f"Tổng chi phí: {total_cost:,.0f} VND")


def print_menu():
    """Hiển thị menu"""

    print("\n========== ENERGY MONITOR ==========")
    print("1. Xem danh sách thiết bị")
    print("2. Cập nhật chỉ số điện")
    print("3. Kích hoạt cảnh báo quá tải")
    print("4. Tính tổng điện & chi phí")
    print("5. Thoát")
    print("====================================")


def main():
    """Hàm điều phối chính"""

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload"
        }
    ]

    while True:

        print_menu()

        try:
            choice = int(input("Chọn chức năng: "))

        except ValueError:
            print("Lựa chọn không hợp lệ!")
            continue

        if choice == 1:
            show_devices(devices)

        elif choice == 2:
            update_indices(devices)

        elif choice == 3:
            activate_overload_warning(devices)

        elif choice == 4:
            show_financial_report(devices)

        elif choice == 5:
            print("Tạm biệt!")
            break

        else:
            print("Vui lòng chọn từ 1-5!")


if __name__ == "__main__":
    main()