# Guideline v1 · Day 24

Guideline v1 giữ toàn bộ ngưỡng v0 và bổ sung cổng trước khi bàn giao:

1. Chạy Side cho mọi hộp có độ cao thay đổi; nếu đáy lệch >0,30 m phải sửa trước khi chuyển.
2. Chạy Front cho mọi hộp có `E3`/`E7`; không chỉ kéo cạnh riêng lẻ khi cần đổi chiều cao.
3. Chạy script trên cả snapshot T và K1; mở mọi cờ không khớp audit trước khi gọi là false alarm.
4. Với E5, quét thêm ít nhất một frame rỗng/thưa của mỗi phần việc và ghi người phân xử.

## Changelog đề xuất đã duyệt

| Đề xuất | Thay đổi | Bằng chứng | Trạng thái |
| --- | --- | --- | --- |
| CR-01 | thêm R_HEADING/R_CENTER để sàng lọc E1/E7 | E1 và E7 xuất hiện ở 5/5 phần v1 | approved |
| CR-02 | bắt buộc Side trước khi lưu hộp có thay đổi z | E2 vòng 1: 5 ca; vòng 2: 5 ca mô phỏng | approved |
| CR-03 | cổng quét frame thưa cho E5 | audit vòng 1 có 5 ca E5 chờ xác minh | approved |
