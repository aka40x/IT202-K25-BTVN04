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
    
    choice = input("Nhập lựa chọn của bạn: ")

    if choice == "1":
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for index, product in enumerate(product_list, 1):
                qty = product["quantity"]
                if qty == 0:
                    status = "Hết hàng"
                elif qty <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                
                print(f"{index}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Tồn kho: {qty} | Đã bán: {product['sold']} | Trạng thái: {status}")

    elif choice == "2":
        p_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        found_product = None
        for product in product_list:
            if product["product_id"] == p_id:
                found_product = product
                break
        
        if found_product:
            buy_qty_str = input("Nhập số lượng khách mua: ")
            if buy_qty_str.isdigit():
                buy_qty = int(buy_qty_str)
                if buy_qty > 0:
                    if buy_qty <= found_product["quantity"]:
                        found_product["quantity"] -= buy_qty
                        found_product["sold"] += buy_qty
                        total_payment = buy_qty * found_product["price"]
                        print(f"Thanh toán: {total_payment}")
                        print("Bán hàng thành công")
                    else:
                        print("Số lượng trong kho không đủ để bán")
                else:
                    print("Số lượng mua không hợp lệ")
            else:
                print("Số lượng mua không hợp lệ")
        else:
            print("Không tìm thấy sản phẩm cần bán")

    elif choice == "3":
        p_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        found_product = None
        for product in product_list:
            if product["product_id"] == p_id:
                found_product = product
                break
        
        if found_product:
            import_qty_str = input("Nhập số lượng nhập thêm: ")
            if import_qty_str.isdigit():
                import_qty = int(import_qty_str)
                if import_qty > 0:
                    found_product["quantity"] += import_qty
                    print("Nhập hàng thành công")
                else:
                    print("Số lượng nhập kho không hợp lệ")
            else:
                print("Số lượng nhập kho không hợp lệ")
        else:
            print("Không tìm thấy sản phẩm cần Nhập kho")

    elif choice == "4":
        total_revenue = 0
        total_sold_count = 0
        best_seller = None
        max_sold = -1

        for product in product_list:
            revenue = product["price"] * product["sold"]
            total_revenue += revenue
            total_sold_count += product["sold"]
            if product["sold"] > max_sold:
                max_sold = product["sold"]
                best_seller = product["product_name"]

        if total_sold_count == 0:
            print("Chưa có doanh thu phát sinh")
        else:
            print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            for index, product in enumerate(product_list, 1):
                revenue = product["price"] * product["sold"]
                print(f"{index}. {product['product_name']} | Đã bán: {product['sold']} | Doanh thu: {revenue}")
            
            print(f"\nTổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_seller}")

    elif choice == "5":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")