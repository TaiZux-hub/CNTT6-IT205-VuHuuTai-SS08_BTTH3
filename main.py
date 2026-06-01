note = ""

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN GIAO HÀNG GRAB EXPRESS =====")
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa trong ghi chú giao hàng")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue

    match choice:
        case "1":
            sender_name = input("Nhập tên người gửi: ")
            sender_phone = input("Nhập số điện thoại người gửi: ")
            pickup_address = input("Nhập địa chỉ lấy hàng: ")
            receiver_name = input("Nhập tên người nhận: ")
            receiver_phone = input("Nhập số điện thoại người nhận: ")
            delivery_address = input("Nhập địa chỉ giao hàng: ")
            note = input("Nhập ghi chú giao hàng: ")

            if sender_name.strip() == "":
                print("Tên người gửi không được bỏ trống")
                continue

            if sender_phone.strip() == "":
                print("Số điện thoại người gửi không được bỏ trống")
                continue

            if pickup_address.strip() == "":
                print("Địa chỉ lấy hàng không được bỏ trống")
                continue

            if receiver_name.strip() == "":
                print("Tên người nhận không được bỏ trống")
                continue

            if receiver_phone.strip() == "":
                print("Số điện thoại người nhận không được bỏ trống")
                continue

            if delivery_address.strip() == "":
                print("Địa chỉ giao hàng không được bỏ trống")
                continue

            if note.strip() == "":
                print("Ghi chú giao hàng không được bỏ trống")
                continue

            sender_name = sender_name.strip().title()
            receiver_name = receiver_name.strip().title()
            pickup_address = pickup_address.strip()
            delivery_address = delivery_address.strip()
            note = note.strip()

            print("\n===== BÁO CÁO THỐNG KÊ ĐƠN HÀNG =====")
            print("Tên người gửi:", sender_name)
            print("Tên người nhận:", receiver_name)
            print("Địa chỉ lấy hàng:", pickup_address)
            print("Địa chỉ giao hàng:", delivery_address)
            print("Ghi chú giao hàng:", note)
            print("Độ dài ghi chú:", len(note))
            print("Số lượng từ trong ghi chú:", len(note.split()))
            print("Ghi chú chữ thường:", note.lower())
            print("Ghi chú chữ hoa:", note.upper())

        case "2":
            order_code = input("Nhập mã đơn hàng: ")

            print("Mã đơn hàng ban đầu:", order_code)

            order_code = order_code.strip().upper()
            order_code = order_code.replace(" ", "-")

            if not order_code.startswith("GRAB-"):
                order_code = "GRAB-" + order_code

            print("Mã đơn hàng sau chuẩn hóa:", order_code)

        case "3":
            sender_phone = input("Nhập số điện thoại người gửi: ")
            receiver_phone = input("Nhập số điện thoại người nhận: ")

            if sender_phone.strip() == "" or receiver_phone.strip() == "":
                print("Số điện thoại không được rỗng")

            elif not sender_phone.isdigit() or not receiver_phone.isdigit():
                print("Số điện thoại không hợp lệ")

            elif len(sender_phone) != 10 or len(receiver_phone) != 10:
                print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")

            else:
                hidden_sender_phone = sender_phone[:3] + "*****" + sender_phone[-2:]
                hidden_receiver_phone = receiver_phone[:3] + "*****" + receiver_phone[-2:]

                print("SĐT người gửi:", hidden_sender_phone)
                print("SĐT người nhận:", hidden_receiver_phone)

        case "4":
            if note.strip() == "":
                print("Chưa có ghi chú giao hàng để tìm kiếm")
                continue

            old_keyword = input("Nhập từ khóa cần tìm: ")
            new_keyword = input("Nhập từ khóa thay thế: ")

            if old_keyword.strip() == "":
                print("Từ khóa cần tìm không được bỏ trống")
                continue

            count_keyword = note.count(old_keyword)

            if count_keyword > 0:
                note = note.replace(old_keyword, new_keyword)

                print("Số lần xuất hiện của từ khóa:", count_keyword)
                print("Ghi chú sau khi thay thế:", note)
            else:
                print("Không tìm thấy từ khóa cần tìm trong ghi chú giao hàng")

        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ!")