# Báo cáo thành viên · vòng 1 · TV4

| Mục | Nội dung |
| --- | --- |
| Vai | Tác giả L4; QA lead (QC5) |
| Việc đã làm | Review L4 qua T → K1 → K2 : 151 → 121 hộp |
| Chỉ số cá nhân | Frame QC chưa quét của L4 |
| Số vòng 1 | **1** (s04f05 trong danh sách quét ban đầu còn `cho_kiem`) |
| Mục tiêu vòng 2 | 0 |
| Thay đổi sẽ thử ở vòng 2 | Khóa mẫu bằng seed 2405 và quét thêm toàn bộ frame thưa của L4, không chỉ 1 frame |

## Lỗi tìm thấy ở vòng 1 (L4, `audit_log_r1.csv`)

| Mã | Lượt K1 | Lượt K2 | Ghi chú |
| --- | ---: | ---: | --- |
| E2 đáy | 1 | 0 | tác giả đã sửa 28 hộp trước khi chuyển (changelog) |
| E3 kích thước | 2 | 0 | |
| E4 sai lớp | 0 | 1 | Cyclist → Pedestrian, mức nặng |
| E5 thiếu vật | 0 | 14 | người đi bộ ≤30 m, mức nặng |
| E6 hộp ma | 0 | 44 | lan can, bụi cây, tường, chính xe thu dữ liệu |
| E7 lệch tâm | 14 | 0 | 1 ca chờ phân xử (dời >1 m) |

Điểm yếu đo được: luật hình học ở K1 bỏ sót 59/59 lỗi E4/E5/E6. Các lỗi này chỉ bắt được khi đối chiếu camera.
