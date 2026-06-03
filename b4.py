# (1) Phân tích và thiết kế giải pháp
# 1. Phân tích Input/Output
# Input
# Lựa chọn menu (int): từ 1 → 5.
# Mã sản phẩm (string).
# Số lượng mua (int).
# Số lượng nhập kho (int).
# Output
# Danh sách sản phẩm và trạng thái tồn kho.
# Thông báo bán hàng thành công.
# Thông báo nhập kho thành công.
# Báo cáo doanh thu.
# Thông báo lỗi khi dữ liệu không hợp lệ.
# 2. Đề xuất giải pháp
# Sử dụng list chứa các dictionary để lưu sản phẩm.
# Dùng while True để hiển thị menu liên tục.
# Dùng strip().upper() để chuẩn hóa mã sản phẩm.
# Dùng vòng lặp for để tìm sản phẩm theo mã.
# Khi bán hàng:
# Kiểm tra tồn kho đủ hay không.
# Giảm quantity.
# Tăng sold.
# Tính tiền thanh toán.
# Khi nhập kho:
# Tăng quantity.
# Khi xem báo cáo:
# Tính doanh thu từng sản phẩm.
# Tính tổng doanh thu.
# Tìm sản phẩm bán chạy nhất.
# Kiểm tra dữ liệu:
# Menu từ 1 đến 5.
# Số lượng phải là số nguyên dương.
# 3. Thiết kế thuật toán
# Khởi tạo product_list

# Lặp vô hạn:
#     Hiển thị menu
#     Nhập lựa chọn

#     Nếu chọn 1:
#         Hiển thị danh sách sản phẩm
#         Xác định trạng thái tồn kho

#     Nếu chọn 2:
#         Nhập mã sản phẩm
#         Nhập số lượng mua
#         Kiểm tra tồn tại
#         Kiểm tra tồn kho
#         Cập nhật số lượng và số lượng bán

#     Nếu chọn 3:
#         Nhập mã sản phẩm
#         Nhập số lượng nhập thêm
#         Cập nhật tồn kho

#     Nếu chọn 4:
#         Tính doanh thu từng sản phẩm
#         Tính tổng doanh thu
#         Tìm sản phẩm bán chạy nhất

#     Nếu chọn 5:
#         Thoát chương trình
#         Kết thúc

# (2) Code Python hoàn chỉnh
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    try:
        choice = int(input("Nhập lựa chọn: "))
    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == 1:
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:\n")

            for i, product in enumerate(product_list, start=1):
                quantity = product["quantity"]

                if quantity == 0:
                    status = "Hết hàng"
                elif quantity <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(
                    f"{i}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Tồn kho: {product['quantity']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Trạng thái: {status}"
                )

    elif choice == 2:
        product_id = input(
            "Nhập mã sản phẩm khách muốn mua: "
        ).strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == product_id:
                found = True

                try:
                    buy_quantity = int(
                        input("Nhập số lượng khách mua: ")
                    )

                    if buy_quantity <= 0:
                        print("Số lượng mua không hợp lệ")
                        break

                except ValueError:
                    print("Số lượng mua không hợp lệ")
                    break

                if buy_quantity > product["quantity"]:
                    print("Số lượng trong kho không đủ để bán")
                    break

                product["quantity"] -= buy_quantity
                product["sold"] += buy_quantity

                total_bill = buy_quantity * product["price"]

                print("Bán hàng thành công!")
                print(f"Khách cần thanh toán: {total_bill}")
                break

        if not found:
            print("Không tìm thấy sản phẩm cần bán")

    elif choice == 3:
        product_id = input(
            "Nhập mã sản phẩm cần nhập thêm: "
        ).strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == product_id:
                found = True

                try:
                    import_quantity = int(
                        input("Nhập số lượng nhập thêm: ")
                    )

                    if import_quantity <= 0:
                        print("Số lượng nhập kho không hợp lệ")
                        break

                except ValueError:
                    print("Số lượng nhập kho không hợp lệ")
                    break

                product["quantity"] += import_quantity

                print("Nhập kho thành công!")
                break

        if not found:
            print("Không tìm thấy sản phẩm cần nhập kho")

    elif choice == 4:
        total_revenue = 0
        best_seller = None
        max_sold = 0

        sold_exist = False

        for product in product_list:
            if product["sold"] > 0:
                sold_exist = True
                break

        if not sold_exist:
            print("Chưa có doanh thu phát sinh.")
        else:
            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====\n")

            for i, product in enumerate(product_list, start=1):
                revenue = product["price"] * product["sold"]

                total_revenue += revenue

                if product["sold"] > max_sold:
                    max_sold = product["sold"]
                    best_seller = product["product_name"]

                print(
                    f"{i}. {product['product_name']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Doanh thu: {revenue}"
                )

            print(f"\nTổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_seller}")

    elif choice == 5:
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")