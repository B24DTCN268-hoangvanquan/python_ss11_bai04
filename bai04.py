# Danh sách sản phẩm ban đầu
product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20, "sold": 5},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 8, "sold": 3},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 3, "sold": 7}
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()

    if choice == "1":
        if len(product_list) > 0:
            print("Danh sách sản phẩm hiện tại:")
            index = 1
            for product in product_list:
                if product["quantity"] == 0:
                    status = "Hết hàng"
                elif product["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                print(f"{index}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Tồn kho: {product['quantity']} | Đã bán: {product['sold']} | Trạng thái: {status}")
                index += 1
        else:
            print("Danh sách sản phẩm hiện đang trống.")

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        quantity_buy = input("Nhập số lượng khách mua: ").strip()
        if not quantity_buy.isdigit() or int(quantity_buy) <= 0:
            print("Số lượng mua không hợp lệ")
        else:
            quantity_buy = int(quantity_buy)
            found = False
            for product in product_list:
                if product["product_id"] == product_id:
                    found = True
                    if quantity_buy > product["quantity"]:
                        print("Số lượng trong kho không đủ để bán")
                    else:
                        product["quantity"] -= quantity_buy
                        product["sold"] += quantity_buy
                        total_price = product["price"] * quantity_buy
                        print(f"Bán thành công! Khách cần thanh toán: {total_price}")
            if not found:
                print("Không tìm thấy sản phẩm cần bán")

    elif choice == "3":
        product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        quantity_add = input("Nhập số lượng nhập thêm: ").strip()
        if not quantity_add.isdigit() or int(quantity_add) <= 0:
            print("Số lượng nhập kho không hợp lệ")
        else:
            quantity_add = int(quantity_add)
            found = False
            for product in product_list:
                if product["product_id"] == product_id:
                    found = True
                    product["quantity"] += quantity_add
                    print("Nhập kho thành công!")
            if not found:
                print("Không tìm thấy sản phẩm cần nhập kho")

    elif choice == "4":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            total_revenue = 0
            best_seller = None
            max_sold = 0
            print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            index = 1
            for product in product_list:
                revenue = product["price"] * product["sold"]
                print(f"{index}. {product['product_name']} | Đã bán: {product['sold']} | Doanh thu: {revenue}")
                total_revenue += revenue
                if product["sold"] > max_sold:
                    max_sold = product["sold"]
                    best_seller = product["product_name"]
                index += 1
            if total_revenue == 0:
                print("Chưa có doanh thu phát sinh.")
            else:
                print(f"Tổng doanh thu: {total_revenue}")
                print(f"Sản phẩm bán chạy nhất: {best_seller}")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
