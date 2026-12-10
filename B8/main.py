"""Chương trình menu dòng lệnh quầy thu ngân Co.opmart. Chạy: python main.py"""
from quay_thu_ngan import make_store, join, serve, merge_v1, merge_v2, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CO.OPMART - QUẦY THU NGÂN =====")
    print("1. Xem hai quầy")
    print("2. Khách vào quầy")
    print("3. Đóng quầy 2, chuyển khách sang quầy 1")
    print("4. Phục vụ khách")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def view_lanes(store):
    """Chức năng 1: in nội dung hai quầy."""
    print("Quầy 1:", store.lanes[0].to_text())
    print("Quầy 2:", store.lanes[1].to_text())


def join_menu(store):
    """Chức năng 2: hỏi quầy, cấp số cho khách mới."""
    lane_text = input("Chọn quầy (1 hoặc 2): ")
    try:
        number = join(store, lane_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Khách số {number} vào quầy {lane_text.strip()}.")


def serve_menu(store):
    """Chức năng 4: hỏi quầy, phục vụ khách đứng đầu quầy đó."""
    lane_text = input("Chọn quầy (1 hoặc 2): ")
    try:
        number = serve(store, lane_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Quầy {lane_text.strip()} phục vụ khách số {number}.")


def close_menu(store):
    """Chức năng 3: chọn giải pháp rồi chuyển hết khách quầy 2 sang quầy 1."""
    solution = input("Chọn giải pháp (1 hoặc 2): ").strip()
    if solution == "1":
        merge = merge_v1
    elif solution == "2":
        merge = merge_v2
    else:
        print("Lựa chọn không hợp lệ.")
        return
    moved = merge(store.lanes[0], store.lanes[1])
    print(f"Đã chuyển {moved} khách sang quầy 1.")


def benchmark_menu():
    """Chức năng 5: in bảng thời gian của hai giải pháp."""
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    for n, ms1, ms2 in benchmark(SIZES):
        print(f"{n} | {ms1:.2f} | {ms2:.2f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    store = make_store()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
        except EOFError:          # hết dữ liệu nhập thì dừng, tránh lặp vô hạn
            break
        if choice == "1":
            view_lanes(store)
        elif choice == "2":
            join_menu(store)
        elif choice == "3":
            close_menu(store)
        elif choice == "4":
            serve_menu(store)
        elif choice == "5":
            benchmark_menu()
        elif choice == "6":
            print("Co.opmart cảm ơn quý khách!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()