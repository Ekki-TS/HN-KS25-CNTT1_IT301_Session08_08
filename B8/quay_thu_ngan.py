"""Nghiệp vụ gộp hàng chờ khi đóng quầy thu ngân ở siêu thị Co.opmart.

Khách lấy số thứ tự đến (số nguyên tăng dần) rồi vào quầy 1 hoặc 2; mỗi quầy là danh sách liên kết đơn có head, tail,
khách đứng theo số tăng dần. Đóng quầy 2 thì chuyển khách sang quầy 1, giữ thứ tự theo số.
Không dùng list Python để lưu hàng chờ.
"""
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Lane:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def add_last(self, value):
        """Có sẵn. Thêm value sau tail."""
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node

    def remove_first(self):
        """Có sẵn. Lấy giá trị ở head; rỗng báo IndexError("danh sách rỗng, không có phần tử để lấy")."""
        if self.head is None:
            raise IndexError("danh sách rỗng, không có phần tử để lấy")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return value

    def to_text(self):
        """Có sẵn. Chuỗi dạng "101 -> 104 -> None"."""
        parts, current = [], self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])


class Store:
    """Có sẵn. Hai quầy và số thứ tự sẽ cấp tiếp theo."""

    def __init__(self):
        self.lanes = (Lane(), Lane())
        self.next_number = 101


def make_store():
    """Có sẵn. Siêu thị mẫu: số 101 đến 110 đã vào hai quầy."""
    store = Store()
    for number, lane in [(101, 0), (102, 1), (103, 1), (104, 0), (105, 0), (106, 1), (107, 1), (108, 1), (109, 0), (110, 1)]:
        store.lanes[lane].add_last(number)
    store.next_number = 111
    store.lanes[1].remove_first()                # khách 102 đã được phục vụ trước đó
    return store


def make_big_lanes(n):
    """Có sẵn. Hai quầy giả lập, mỗi quầy n khách: quầy 1 số chẵn, quầy 2 số lẻ."""
    a, b = Lane(), Lane()
    for k in range(n):
        a.add_last(2 * k)
        b.add_last(2 * k + 1)
    return a, b


def lane_index(text):
    """Có sẵn. "1" -> 0, "2" -> 1; sai báo ValueError("Quầy phải là 1 hoặc 2")."""
    text = text.strip()
    if text not in ("1", "2"):
        raise ValueError("Quầy phải là 1 hoặc 2")
    return int(text) - 1


def join(store, lane_text):
    """Cấp số tiếp theo cho khách vào quầy lane_text, trả về số đó."""
    index = lane_index(lane_text)                # kiểm tra quầy trước, sai thì chưa cấp số
    number = store.next_number
    store.next_number += 1
    store.lanes[index].add_last(number)
    return number


def serve(store, lane_text):
    """Quầy lane_text phục vụ khách đầu hàng, trả về số; quầy trống báo ValueError("Quầy <k> không có khách")."""
    index = lane_index(lane_text)
    lane = store.lanes[index]
    if lane.head is None:
        raise ValueError(f"Quầy {index + 1} không có khách")
    return lane.remove_first()


def merge_v1(a, b):
    """Giải pháp 1. Chuyển mọi node của b sang a để a tăng dần theo số; b thành rỗng; không tạo node mới, không dùng list;
    head, tail của cả hai đúng. Trả về số khách đã chuyển."""
    moved = 0
    while b.head is not None:
        node = b.head                            # tháo node đầu của quầy 2
        b.head = node.next
        node.next = None
        moved += 1
        if a.head is None:                       # quầy 1 đang trống
            a.head = node
            a.tail = node
        elif node.value < a.head.value:          # nhỏ hơn mọi số trong quầy 1: chèn vào đầu
            node.next = a.head
            a.head = node
        else:                                    # tìm từ đầu quầy 1 chỗ đứng đúng của node
            prev = a.head
            while prev.next is not None and prev.next.value <= node.value:
                prev = prev.next
            node.next = prev.next
            prev.next = node
            if node.next is None:                # chèn ở cuối thì cập nhật tail
                a.tail = node
    b.tail = None
    return moved


def merge_v2(a, b):
    """Giải pháp 2: cùng kết quả, cách làm khác, nhanh hơn rõ rệt; hai quầy 100.000 khách mỗi quầy trong 1 giây."""
    moved = 0
    x, y = a.head, b.head                        # x chạy trên quầy 1, y chạy trên quầy 2
    head = None
    tail = None
    while x is not None and y is not None:
        if y.value < x.value:
            take = y
            y = y.next
            moved += 1
        else:
            take = x
            x = x.next
        if tail is None:
            head = take
        else:
            tail.next = take
        tail = take
    if x is not None:                            # quầy 1 còn dư: nối nguyên đoạn còn lại
        rest, last = x, a.tail
    else:                                        # quầy 2 còn dư: nối nguyên đoạn, đếm số khách
        rest, last = y, b.tail
        node = y
        while node is not None:
            moved += 1
            node = node.next
    if rest is not None:
        if tail is None:
            head = rest
        else:
            tail.next = rest
        tail = last
    a.head = head
    a.tail = tail
    b.head = None
    b.tail = None
    return moved


def benchmark(sizes, number=1):
    """Với từng n: đo (ms) mỗi giải pháp trên một cặp make_big_lanes(n) mới (thời gian tạo không tính). Trả về list bộ (n, ms 1, ms 2)."""
    rows = []
    for n in sizes:
        times = []
        for solution in (merge_v1, merge_v2):
            total = 0.0
            for _ in range(number):
                a, b = make_big_lanes(n)         # cặp quầy mới cho mỗi lần đo
                start = timeit.default_timer()
                solution(a, b)
                total += timeit.default_timer() - start
            times.append(total / number * 1000)
        rows.append((n, times[0], times[1]))
    return rows