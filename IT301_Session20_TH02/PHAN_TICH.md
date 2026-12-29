# Phân tích và thiết kế: lịch khám Tâm Anh

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Gặp bẫy |
|---|---|---|---|
| 1. Xem lịch khám | Không nhập | In từng lượt kèm vị trí đánh số từ 0 | Lịch rỗng báo Chưa có lượt khám nào |
| 2. Tra lượt bác sĩ | Mã bác sĩ | In các lượt giữ vị trí gốc và đoạn từ i đến j | Chưa có lịch (đầu, giữa, cuối, rỗng) báo vị trí chèn i, sai mã báo Lỗi |
| 3. Thêm lượt khám | Mã bác sĩ, giờ, mã bệnh nhân | Chèn đúng chỗ theo (bác sĩ, giờ) và báo vị trí | Sai mã, sai giờ hoặc bác sĩ đã có lịch cùng giờ báo Lỗi |
| Menu | Chọn số từ 1 đến 4 | Chạy mục chọn, chọn 4 báo tổng lượt và thoát | Ngoài 1 đến 4 báo Lựa chọn không hợp lệ |

## 2. Luồng chương trình
1. Khởi tạo lịch mẫu gồm 8 lượt khám đã xếp theo mã bác sĩ và giờ.
2. Lặp lại việc in menu chính và nhận lựa chọn từ 1 đến 4.
3. Chọn 1: in toàn bộ lịch khám với vị trí từ 0.
4. Chọn 2: nhập mã bác sĩ, tìm vị trí đầu và vị trí sau cuối bằng tìm kiếm nhị phân rồi in các lượt khám (hoặc vị trí chèn nếu chưa có).
5. Chọn 3: nhập bác sĩ, giờ, bệnh nhân; kiểm tra hợp lệ và chưa trùng giờ trong đoạn của bác sĩ đó rồi chèn vào đúng chỗ.
6. Chọn 4: in tổng số lượt khám hiện có và thoát, nhập sai báo lỗi rồi lặp lại.

## 3. first_position và after_last: giải thuật, chạy tay
Giải thuật chung (chỉ khác đúng một dấu so sánh):
- B1: Đặt lo = 0, hi = len(visits) - 1, pos = len(visits).
- B2: Khi lo <= hi thì tính mid = (lo + hi) // 2.
- B3: Nếu điều kiện đúng thì ghi pos = mid và thu hẹp sang trái hi = mid - 1; ngược lại tăng lo = mid + 1.
- B4: Hết vòng lặp trả về pos.
- Khác biệt duy nhất: first_position dùng visits[mid][0] >= doctor, còn after_last dùng visits[mid][0] > doctor.

Chạy tay trên dữ liệu mẫu (8 lượt: 2 BS101, 3 BS104, 1 BS108, 2 BS112):
- Với BS104:
  - first_position: mid = 3 (BS104 >= BS104) -> pos = 3, hi = 2; mid = 1 (BS101 < BS104) -> lo = 2; mid = 2 (BS104 >= BS104) -> pos = 2, hi = 1 -> trả 2.
  - after_last: mid = 3 (BS104 > BS104 sai) -> lo = 4; mid = 5 (BS108 > BS104) -> pos = 5, hi = 4; mid = 4 (BS104 > BS104 sai) -> lo = 5 -> trả 5.
- Với BS105:
  - first_position: mid = 3 (BS104 < BS105) -> lo = 4; mid = 5 (BS108 >= BS105) -> pos = 5, hi = 4; mid = 4 (BS104 < BS105) -> lo = 5 -> trả 5.
  - after_last: mid = 3 (BS104 < BS105) -> lo = 4; mid = 5 (BS108 > BS105) -> pos = 5, hi = 4; mid = 4 (BS104 < BS105) -> lo = 5 -> trả 5.

## 4. So với cách "gặp là dừng rồi đi hai phía"
- Cách gặp rồi đi ngược, đi xuôi phải duyệt từng bước qua cả k lượt khám của bác sĩ nên chậm O(log n + k) (khi bác sĩ có rất nhiều lượt sẽ gần như duyệt tuyến tính O(n)), lại dễ sót lượt đầu hoặc cuối nếu viết sai biên.
- Cách dùng hai lần tìm kiếm nhị phân chỉ mất O(log n) để xác định chính xác đoạn [start, end) và số lượt k = end - start (cộng O(k) nếu lấy bản sao các lượt đó).

## 5. Thêm lượt khám và Big-O
- Trong add_visit: tìm đoạn [start, end) của bác sĩ bằng first_position và after_last, sau đó dùng tìm kiếm nhị phân ngay trong [start, end) theo giờ để tìm vị trí đầu tiên có giờ >= time; kiểm tra trùng giờ ngay tại vị trí đó rồi dùng insert chèn vào.
- Big-O:
  - Tra cứu khoảng vị trí (first_position, after_last): thời gian O(log n), bộ nhớ phụ O(1); visits_of trích k lượt mất O(log n + k) thời gian và O(k) bộ nhớ phụ.
  - Thêm lượt khám (add_visit): tìm vị trí mất O(log n), nhưng chèn vào list bằng insert phải dịch các phần tử sau nên tổng thời gian là O(n), bộ nhớ phụ O(1).
