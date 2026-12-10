# Phân tích và thiết kế: quầy thu ngân Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hai quầy | Không có | Quầy 1: 101 -> 104 -> 105 -> 109 -> None và Quầy 2: ... -> None | Không có; quầy trống in Quầy 2: None |
| 2. Khách vào quầy | Quầy (chuỗi 1 hoặc 2, bỏ khoảng trắng hai đầu) | Khách số <số> vào quầy <k>.; số cấp tăng dần từ 111 | Quầy là 3, 0, a, rỗng: Lỗi: Quầy phải là 1 hoặc 2 (chưa cấp số) |
| 3. Đóng quầy 2, chuyển khách sang quầy 1 | Giải pháp (chuỗi 1 hoặc 2) | Đã chuyển <số> khách sang quầy 1. (quầy 2 rỗng, quầy 1 vẫn tăng dần) | Giải pháp khác 1, 2: Lựa chọn không hợp lệ.; quầy 2 đã rỗng: Đã chuyển 0 khách sang quầy 1. |
| 4. Phục vụ khách | Quầy (chuỗi) | Quầy <k> phục vụ khách số <số>. | Quầy sai: Lỗi: Quầy phải là 1 hoặc 2; quầy trống: Lỗi: Quầy <k> không có khách |
| 5. Đo so sánh hai giải pháp | Không có | Bảng n \| giải pháp 1 (ms) \| giải pháp 2 (ms) với n = 500, 1000, 2000 | Không có |
| 6. Thoát | Không có | Co.opmart cảm ơn quý khách! | Không có |
| Menu chính | Chuỗi | Chạy chức năng tương ứng | Ngoài 1 đến 6: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6. rồi hỏi lại |

## 2. Luồng chương trình

main tạo siêu thị mẫu rồi lặp: in menu, đọc lựa chọn, gọi hàm tương ứng, quay lại menu cho đến khi chọn 6 (hoặc hết dữ liệu nhập thì dừng).
=> Mỗi quầy là Lane: danh sách liên kết đơn có head và tail, khách đứng theo số tăng dần. Khách mới thêm vào cuối (add_last) nên vẫn tăng dần vì số cấp luôn lớn hơn mọi số trước.
=> join kiểm tra quầy bằng lane_index trước, rồi mới cấp next_number và thêm vào cuối quầy; quầy sai thì không mất số.
=> serve kiểm tra quầy, quầy trống báo lỗi, ngược lại lấy khách đầu hàng bằng remove_first.
=> Chức năng 3 hỏi giải pháp, gọi merge_v1 hoặc merge_v2 với (quầy 1, quầy 2): nối các node của quầy 2 vào quầy 1 theo thứ tự số, quầy 2 thành rỗng, trả về số khách đã chuyển.
=> Mọi ValueError được bắt ở menu và in dạng Lỗi + thông báo

## 3. Hai giải pháp

Cả hai không tạo node mới, không dùng list: chỉ đổi con trỏ next của các node có sẵn, rồi gán lại head, tail của quầy 1 và đặt quầy 2 về rỗng

### Giải pháp 1

Với mỗi khách ở quầy 2 (từ đầu hàng), tháo node ra rồi tìm chỗ đứng trong quầy 1 bằng cách đi từ head quầy 1, tới khi gặp node có số lớn hơn thì chèn vào trước đó

merge_v1(a, b):
    đếm = 0
    khi b còn node:
        node = tháo node đầu của b; đếm += 1
        nếu a rỗng: node thành head và tail của a
        ngược lại nếu node nhỏ hơn head của a: chèn vào đầu a
        ngược lại: đi từ head a tới node cuối cùng không lớn hơn node, chèn sau đó;
                   nếu chèn ở cuối thì cập nhật tail
    b.tail = None
    trả đếm


Mỗi lần chèn phải đi từ đầu quầy 1 nên tốn O(n) (n là số khách quầy 1, tăng dần khi chèn thêm)

### Giải pháp 2

Gộp hai danh sách đã tăng dần bằng hai con trỏ chạy song song: so hai node đầu, lấy node nhỏ hơn nối vào kết quả, cho con trỏ đó đi tiếp. Khi một quầy hết thì nối nguyên đoạn còn lại của quầy kia

merge_v2(a, b):
    x = head a; y = head b; head = tail = None; đếm = 0
    khi x và y đều còn:
        lấy node nhỏ hơn giữa x và y (bằng nhau lấy của a);
        nếu lấy từ y thì đếm += 1; nối vào cuối kết quả
    nếu x còn: nối nguyên đoạn x, tail = a.tail cũ
    ngược lại nếu y còn: nối nguyên đoạn y, tail = b.tail cũ, đếm thêm số node đoạn y
    a.head, a.tail = head, tail; b.head = b.tail = None
    trả đếm

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n·m): m khách quầy 2, mỗi khách đi qua tới n + m node quầy 1; n = m thì O(n²). Số đo: n gấp đôi thì gấp 4 đến 5 lần | O(n + m): mỗi node xét một lần. Số đo: n gấp đôi thì gấp khoảng 1,5 đến 2,5 lần |
| Bộ nhớ phụ | O(1) | O(1) |
| Độ dễ đọc | Dễ hiểu ý: "chèn từng người vào đúng chỗ", nhưng nhiều nhánh (quầy 1 rỗng, chèn đầu, giữa, cuối) | Ngắn gọn hơn ở vòng lặp chính, nhưng phần nối đoạn còn dư và cập nhật tail cần tập trung |
| Dễ bảo trì | Dễ sai ở việc cập nhật tail khi chèn cuối | Dễ sai ở đoạn dư và tail, nhưng chỉ có một chỗ |
| Phù hợp ngày đông khách | Không: hàng nghìn khách thì chậm theo bình phương | Có: hai quầy 100.000 khách mỗi quầy gộp trong khoảng 12 ms |

Phiên bản Python, máy đo: Python 3.14.5

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 500 | 8,61 | 0,06 |
| 1.000 | 35,32 (x4,1) | 0,15 (x2,5) |
| 2.000 | 166,68 (x4,7) | 0,23 (x1,5) |

Giải pháp 1 gấp khoảng 4 lần khi n gấp đôi, đúng với O(n²); giải pháp 2 gần tuyến tính

Lựa chọn và lý do: chọn giải pháp 2. Hai quầy đã tăng dần sẵn nên chỉ cần gộp một lượt, không có lý do đi lại từ đầu quầy 1 cho mỗi khách. Ngày đông khách thời gian chỉ tăng tuyến tính (hai quầy 100.000 khách trong khoảng 12 ms), còn giải pháp 1 sẽ chậm theo bình phương. Bộ nhớ phụ hai giải pháp như nhau, nên không có gì đánh đổi đáng kể ngoài việc giải pháp 2 cần cẩn thận hơn ở tail