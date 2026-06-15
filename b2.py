from pos_logic import (DRINK_MENU, calculate_total)

import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


def menu():
    title = f" HIGHLANDS MINI POS ".center(50, "=")
    print(f"""
{title}
1. Xem thực đơn
2. Thêm món vào giỏ
3. Xem giỏ hàng & Tính tổng tiền
4. Thanh toán & Xóa giỏ hàng
5. Thoát ca làm việc
{len(title) * "="}""")


def view_menu(menu):
    print("===== THỰC ĐƠN =====")
    for drink_code, drink_info in menu.items():
        print(f"{drink_code} - {drink_info['name']} - {drink_info['price']:,} VNĐ")
    logging.info("View menu successfully")


def add_to_order(drink_menu, current_order):
    print("--- THÊM MÓN VÀO GIỎ ---")

    drink_code = input("Nhập mã đồ uống: ").strip().upper()
    if drink_code not in drink_menu:
        print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")

        logging.warning(
            f"ItemNotFoundError - Code: {drink_code}")
        return
    
    try:
        quantity = int(input("Nhập số lượng: "))

        if (quantity <= 0):
            print("Số lượng phải lớn hơn 0!")
            logging.warning(f"InvalidQuantityError - Quantity: {quantity}")
            return

        drink = drink_menu[drink_code]
        current_order.append(
            {
                "code": drink_code,
                "name": drink["name"],
                "price": drink["price"],
                "quantity": quantity
            }
        )

        logging.info(f"Added {quantity} of {drink_code} to order")
        print(f"Đã thêm {quantity} x {drink['name']} vào giỏ hàng.")

    except ValueError:
        print("Vui lòng nhập số lượng là một số nguyên!")
        logging.error("ValueError - Invalid quantity input")


# def calculate_total(order):
#     total = 0
#     for item in order:
#         total += item["price"] * item["quantity"]
#     return total


def view_order(order):
    if (len(order) == 0):
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("--- GIỎ HÀNG HIỆN TẠI ---")
    print(f"{'Mã SP':<6} | {'Tên đồ uống':<20} | {'Đơn giá':<10} | {'Số lượng':<8} | Thành tiền")

    for item in order:
        subtotal = item["price"] * item["quantity"]
        print(f"{item['code']:<6} | {item['name']:<20} | {item['price']:,} | {item['quantity']:<8} | {subtotal:,} VNĐ")

    total = calculate_total(order)
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")


def checkout(order):
    if (len(order) == 0):
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    total = calculate_total(order)

    print("--- THANH TOÁN ---")
    print(
        f"Tổng tiền cần thanh toán: {total:,} VNĐ")

    confirm = input(f"Xác nhận thanh toán {total:,} VNĐ? (y/n): ").strip().lower()

    if (confirm == "y"):
        print("Thanh toán thành công.")
        logging.info("Checkout successful")
        order.clear()
        print("Giỏ hàng đã được làm trống.")
    elif (confirm == "n"):
        print("Đã hủy thao tác thanh toán. Quay lại menu chính.")
    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")


def main():
    # DRINK_MENU = {
    #     "P1": {"name": "Phin Sữa Đá", "price": 35000},
    #     "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    #     "T1": {"name": "Trà Sen Vàng", "price": 45000}
    # }

    current_order = []

    while True:
        menu()
        user_choice = input("Nhập lựa chọn của bạn (1-5): ")

        match user_choice:
            case "1":
                view_menu(DRINK_MENU)
            case "2":
                add_to_order(DRINK_MENU, current_order)
            case "3":
                view_order(current_order)
            case "4":
                checkout(current_order)
            case "5":
                print("Đã thoát ca làm việc. Hẹn gặp lại! ")
                logging.info("Cashier logged out. System shutdown.")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại")


if __name__ == "__main__":
    main()
