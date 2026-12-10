"""Chương trình menu dòng lệnh lệnh chuyển tiền chờ Agribank. Chạy: python main.py"""
from lenh_cho import make_line, money, submit, pending_total, process, bench_drain, memory_per_item

SIZES = (10000, 20000, 40000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AGRIBANK - LỆNH CHUYỂN TIỀN CHỜ XỬ LÝ =====")
    print("1. Xem lệnh chờ")
    print("2. Nhập lệnh")
    print("3. Xử lý lệnh")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    line = make_line()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                current = line.head
                while current is not None:
                    code, account, amount = current.value
                    print(f"{code} | {account} | {money(amount)}")
                    current = current.next
                print(f"Tổng: {line.size} lệnh, {money(pending_total(line))}")

            elif choice == "2":
                account = input("Nhập số tài khoản nhận: ")
                amount = input("Nhập số tiền: ")
                code, _, amt = submit(line, account, amount)
                print(
                    f"Đã nhập {code}: {money(amt)}. Còn {line.size} lệnh chờ.")

            elif choice == "3":
                k_text = input("Nhập số lệnh cần xử lý: ")
                processed = process(line, k_text)
                for code, _, amt in processed:
                    print(f"Đã xử lý {code}: {money(amt)}")
                print(f"Còn {line.size} lệnh chờ.")

            elif choice == "4":
                slot_bytes, node_bytes = memory_per_item()
                print(
                    f"Bộ nhớ mỗi phần tử: list = {slot_bytes:.1f} byte, Node = {node_bytes:.1f} byte")
                for n, ms_list, ms_linked in bench_drain(SIZES):
                    print(
                        f"n = {n}: list.pop(0) = {ms_list:.3f} ms, remove_first = {ms_linked:.3f} ms")

            elif choice == "5":
                print("Agribank cảm ơn quý khách!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as e:
            print(f"Lỗi: {e}")


if __name__ == "__main__":
    main()
