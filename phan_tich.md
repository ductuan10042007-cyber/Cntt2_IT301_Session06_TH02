
# PHÂN TÍCH - AHAMOVE ROUTE CLI

## 1. Mô tả bài toán

Ahamove cần quản lý lộ trình giao hàng của tài xế.

Lộ trình được lưu bằng một list Python.
Mỗi phần tử là tên của một điểm dừng.

Ví dụ:

    route = [
        "Kho Quận 1",
        "Chợ Bến Thành",
        "Nhà thờ Đức Bà",
        "Landmark 81",
        "Thảo Điền"
    ]

Các thao tác gồm:
- Xem lộ trình.
- Chèn điểm dừng.
- Xóa điểm dừng.
- Đảo ngược lộ trình.
- Xoay lộ trình từ điểm thứ k.
- Thoát chương trình.

Mục tiêu là tự cài đặt thao tác bằng vòng lặp và chỉ số,
đồng thời đếm số điểm phải dịch hoặc số lần đổi chỗ.

---

## 2. Phân tích Input / Output

### 2.1. Chức năng xem lộ trình

Input:
- Danh sách các điểm dừng.

Output:
- Danh sách được đánh số thứ tự.
- Các điểm được nối bằng dấu ->.

Ví dụ:

    1. Kho Quận 1 -> 2. Chợ Bến Thành -> 3. Nhà thờ Đức Bà

Trường hợp danh sách rỗng:
- Thông báo lộ trình đang trống.

### 2.2. Chức năng chèn điểm dừng

Input:
- route: Danh sách lộ trình.
- position: Vị trí cần chèn.
- name: Tên điểm dừng.

Điều kiện:
- Vị trí từ 1 đến n + 1.
- Tên điểm dừng không được để trống.

Output:
- Trả về True và số điểm đã dịch nếu thành công.
- Trả về False nếu dữ liệu không hợp lệ.

Ví dụ:

    route = ["A", "B", "C", "D", "E"]

    insert_stop(route, 2, "X")

Kết quả:

    ["A", "X", "B", "C", "D", "E"]

Số điểm dịch: 4.

Các trường hợp biên:
- Chèn đầu: dịch n điểm.
- Chèn giữa: dịch các điểm từ vị trí chèn đến cuối.
- Chèn cuối: dịch 0 điểm.
- Vị trí ngoài phạm vi: từ chối.
- Tên rỗng: từ chối.

### 2.3. Chức năng xóa điểm dừng

Input:
- route: Danh sách lộ trình.
- position: Vị trí cần xóa.

Điều kiện:
- Danh sách không được rỗng.
- Vị trí từ 1 đến n.

Output:
- Trả về tên điểm đã xóa.
- Trả về số điểm phải dịch.

Ví dụ:

    route = ["A", "B", "C", "D", "E"]

    remove_stop(route, 2)

Kết quả:

    ["A", "C", "D", "E"]

Điểm bị xóa: B.

Số điểm dịch: 3.

Các trường hợp biên:
- Xóa đầu: dịch n - 1 điểm.
- Xóa giữa: dịch các điểm phía sau lên trước.
- Xóa cuối: dịch 0 điểm.
- Xóa khi danh sách rỗng: từ chối.
- Vị trí sai: từ chối.

### 2.4. Chức năng đảo đoạn

Input:
- route: Danh sách lộ trình.
- left: Chỉ số bắt đầu.
- right: Chỉ số kết thúc.

Output:
- Đảo thứ tự các phần tử trong đoạn.
- Trả về số lần đổi chỗ.

Cách thực hiện:
- Dùng hai biến left và right.
- Đổi chỗ hai phần tử.
- Tăng left.
- Giảm right.
- Lặp khi left nhỏ hơn right.

### 2.5. Chức năng đảo toàn bộ lộ trình

Input:
- route: Danh sách lộ trình.

Output:
- Đảo ngược toàn bộ danh sách.
- Trả về số lần đổi chỗ.

Ví dụ:

    ["A", "B", "C", "D", "E"]

Kết quả:

    ["E", "D", "C", "B", "A"]

Số lần đổi chỗ: 2.

### 2.6. Chức năng xoay lộ trình

Input:
- route: Danh sách lộ trình.
- k: Vị trí bắt đầu.

Điều kiện:
- k phải nằm trong khoảng từ 1 đến n.
- Danh sách không được rỗng.

Output:
- Xoay danh sách tại chỗ.
- Trả về số lần đổi chỗ.

Ví dụ:

    ["A", "B", "C", "D", "E"]

Bắt đầu từ điểm thứ 3.

Kết quả:

    ["C", "D", "E", "A", "B"]

Các trường hợp biên:
- k = 1: Giữ nguyên danh sách.
- k = n: Đưa điểm cuối lên đầu.
- k ngoài phạm vi: Không thay đổi danh sách.
- Danh sách rỗng: Không thực hiện xoay.

---

## 3. Phân tích số điểm phải dịch

Với n điểm dừng:

### 3.1. Chèn điểm

| Vị trí | Số điểm phải dịch |
|---|---|
| Đầu | n |
| Giữa, vị trí i | n - i + 1 |
| Cuối, vị trí n + 1 | 0 |

### 3.2. Xóa điểm

| Vị trí | Số điểm phải dịch |
|---|---|
| Đầu | n - 1 |
| Giữa, vị trí i | n - i |
| Cuối, vị trí n | 0 |

Nhận xét:

- Chèn đầu tốn nhiều thao tác dịch nhất.
- Chèn cuối không cần dịch phần tử.
- Xóa đầu cần dịch toàn bộ phần tử phía sau.
- Xóa cuối không cần dịch phần tử.

---

## 4. Phân tích thuật toán và Big-O

| Chức năng | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Xem lộ trình | O(n) | O(n) cho chuỗi kết quả |
| Chèn điểm | O(n) | O(1) |
| Xóa điểm | O(n) | O(1) |
| Đảo đoạn | O(n) | O(1) |
| Đảo toàn bộ | O(n) | O(1) |
| Xoay lộ trình | O(n) | O(1) |

Chú ý:
- Việc mở rộng list khi chèn có thể cần cấp phát lại bộ nhớ nội bộ.
- Các thuật toán đảo và xoay không tạo list phụ.
- Độ phức tạp của xoay là O(n), phù hợp với lộ trình dài.

---

## 5. Chạy tay thuật toán rotate_route

Dữ liệu ban đầu:

    route = ["A", "B", "C", "D", "E"]
    k = 3

Mục tiêu:

    ["C", "D", "E", "A", "B"]

### Bước 1: Đảo đoạn trước điểm thứ k

Đảo đoạn từ chỉ số 0 đến 1.

Ban đầu:

    ["A", "B", "C", "D", "E"]

Đổi A và B:

    ["B", "A", "C", "D", "E"]

Số lần đổi chỗ: 1.

### Bước 2: Đảo đoạn từ điểm thứ k đến cuối

Đảo đoạn từ chỉ số 2 đến 4.

Ban đầu:

    ["B", "A", "C", "D", "E"]

Đổi C và E:

    ["B", "A", "E", "D", "C"]

Số lần đổi chỗ: 1.

### Bước 3: Đảo toàn bộ danh sách

Ban đầu:

    ["B", "A", "E", "D", "C"]

Đổi B và C:

    ["C", "A", "E", "D", "B"]

Đổi A và D:

    ["C", "D", "E", "A", "B"]

Số lần đổi chỗ: 2.

Kết quả cuối cùng:

    ["C", "D", "E", "A", "B"]

Tổng số lần đổi chỗ:

    1 + 1 + 2 = 4 lần.

### Vì sao ba lần đảo cho kết quả đúng?

Gọi danh sách ban đầu gồm hai nhóm:

- Nhóm thứ nhất: A, B.
- Nhóm thứ hai: C, D, E.

Sau lần đảo thứ nhất, nhóm đầu bị đảo thứ tự.

Sau lần đảo thứ hai, nhóm sau cũng bị đảo thứ tự.

Sau lần đảo thứ ba, cả hai nhóm được đảo lại thứ tự nội bộ và đổi vị trí cho nhau.

Kết quả là nhóm thứ hai đứng trước nhóm thứ nhất,
đồng thời thứ tự các phần tử bên trong mỗi nhóm được khôi phục.

### Công thức số lần đổi chỗ

Với n phần tử và điểm bắt đầu k:

Số lần đổi chỗ:

    floor((k - 1) / 2)
    + floor((n - k + 1) / 2)
    + floor(n / 2)

Độ phức tạp:

    O(n)

Bộ nhớ phụ:

    O(1)

---

## 6. So sánh với cách cắt lát

Cách dùng cắt lát:

    route = route[k - 1:] + route[:k - 1]

Nhược điểm:
- Tạo các list trung gian.
- Cần thêm bộ nhớ phụ O(n).
- Có thể không đáp ứng yêu cầu xoay tại chỗ.

Cách sử dụng ba lần đảo:
- Không tạo list mới.
- Chỉ đổi chỗ các phần tử trực tiếp.
- Sử dụng bộ nhớ phụ O(1).
- Thời gian thực hiện O(n).

---

## 7. Xử lý dữ liệu sai

Chương trình kiểm tra:

1. Vị trí chèn không phải số nguyên.
2. Vị trí chèn nằm ngoài phạm vi.
3. Tên điểm dừng rỗng.
4. Xóa khi lộ trình rỗng.
5. Vị trí xóa không hợp lệ.
6. Lựa chọn menu chính không hợp lệ.
7. Lựa chọn menu phụ không hợp lệ.
8. Giá trị k không phải số nguyên.
9. Giá trị k nằm ngoài phạm vi.

Khi dữ liệu sai, chương trình thông báo lỗi và quay lại menu,
không làm dừng chương trình.

---

## 8. Kết luận

Ahamove Route CLI sử dụng list một chiều để quản lý các điểm dừng.

Các thao tác chèn và xóa được tự cài đặt bằng vòng lặp.

Các thao tác đảo và xoay sử dụng chỉ số và đổi chỗ trực tiếp.

Thuật toán xoay bằng ba lần đảo có:
- Thời gian O(n).
- Bộ nhớ phụ O(1).
- Không sử dụng cắt lát.
- Có thể xử lý lộ trình dài 200.000 điểm.
