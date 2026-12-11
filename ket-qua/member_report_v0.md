# Báo cáo thành viên · vòng 1

| Thành viên | Phần việc | Pre-label thật | Trạng thái |
| ---------- | --------- | -------------: | ---------- |
| TV1        | L1        |     173 cuboid | Chờ T/K2 vòng 1 |
| TV2        | L2        |     183 cuboid | Đã xong (`r1_L2_T`, `r1_L1_K1`, `r1_L5_K2`, 126 dòng audit) |
| TV3        | L3        |     119 cuboid | Đã xong (`r1_L3_T`, `r1_L2_K1`, `r1_L1_K2`, 72 dòng audit) |
| TV4        | L4        |     151 cuboid | Đã xong L4 (76 dòng audit) |
| TV5        | L5        |     190 cuboid | Đã xuất bản T, K1 và K2 từ CVAT task 29 |

## L5 · kết quả vòng 1 trên CVAT

- Task 29 có sáu frame. Snapshot có 190 cuboid ở `r0`, 81 ở T, 82 ở K1 và 81 ở K2. Rà soát K1 và K2 có AI hỗ trợ.
- K1 thêm một Car bị bỏ sót (E5 nặng). K2 chỉnh hai chiều rộng Truck (E3), đảo hướng một Car (E1) và bỏ một hộp Car có 0 điểm LiDAR (E6). Hai ca `3103` và `3230` còn chờ xác nhận.
- `prelabel.py cost` ghép hình học giữa `r0` và K2, cho 73 hộp giữ nguyên, 4 hộp chỉnh, 113 hộp xóa và 4 hộp thêm. Chi phí 39,9 đơn vị so với 81 nếu vẽ tay, tiết kiệm 50,7% theo công thức lab.

## TV2 · vòng 1

- Tác giả L2 (`r1_L2_T.csv`): rà `183` pre-label trên LiDAR Data-VF và camera, xuất `177` hộp (xóa hộp ma ego/thưa, tách đôi `Bus`, sửa `Bus` tại `s02f00`/`s02f01`, chỉnh `E2`/`E7` trên các hộp chưa chuyển K1; giữ nguyên 41 ID để đối chiếu đủ với audit lượt 2 của `TV3`).
- K1 của L1 (`r1_L1_K1.csv`, `165` hộp): ghi `45` dòng audit lượt 2 (`E2`, `E6`, `E7`, `E1`, `E3` và `1` `E5` nặng `s01f05` `Truck` ở `21,7 m`).
- Bản L5 trước khi có kết quả CVAT có `182` hộp và `81` dòng audit lượt 3 (`E2`, `E6`, `E7`, `E1`). Các dòng dùng ID dạng `p…` thuộc bản cũ. Xem kết quả CVAT hiện tại ở mục L5 bên dưới.
- Sprint script (`checks.py`): thay quy tắc `abs(yaw) > 2,8` bằng `R_HEADING` (PCA thân xe `span > 2,2 m` & dòng xe cùng làn) và `R_CENTER`, `R_OVERLAP`, `R_OCCLUSION`. Kết quả vòng 1 trên 10 snapshot `_T` + `_K1`: **Recall = `0,606` (157/259)**, **Precision tối thiểu = `0,187` (157/841)** (trước khi chỉnh là `0,373` / `0,019`).
- Chỉ số cá nhân vòng 1 (`cờ không khớp / 10 hộp` trên nhóm đã audit đủ): tổng `841 - 157 = 684` cờ chưa khớp trên `1.617` lượt hộp (`4,23` cờ / 10 hộp trên toàn bộ 10 snapshot gồm cả phần chưa review). Mục tiêu vòng 2: giảm mạnh cờ lệch ở các phần đã review (`R_CENTER` / `R_DAY`) và nâng recall tổng lên `≥ 0,68`.

## TV3 · vòng 1

- Tác giả L3: sửa pre-label 13/119 hộp, xuất `r1_L3_T.csv`.
- K1 của L2 (tác giả TV2): 44 dòng audit lượt 2, xuất `r1_L2_K1.csv`.
- K2 của L1 (tác giả TV1): 28 dòng audit lượt 3, xuất `r1_L1_K2.csv`.
- Gom audit và snapshot: `audit_log_r1.csv` hiện chỉ có 72 dòng của TV3; snapshot của thành viên khác giữ bản gốc để họ thay bằng bản của mình.
- Cách phát hiện lỗi (review mô phỏng, không cần point cloud): E3 theo khoảng kích thước của `checks.py`; E1 khi hướng chéo >20° so với trục đường hoặc lật ~180° so với đa số frame của cùng vật đứng yên; E2 khi đáy lệch >0,30 m so với cùng vật ở frame khác (>0,50 m so với hộp lân cận nếu không nối được); E6 bằng `rule_overlap`.
- Chỉ số cá nhân: dòng audit thiếu mã lỗi/mức/bằng chứng = 0/72.

## TV4 · vòng 1

| Mục | Nội dung |
| --- | --- |
| Vai | Tác giả L4; QA lead (QC5) |
| Việc đã làm | Review L4 qua T → K1 → K2 : 151 → 121 hộp |
| Chỉ số cá nhân | Frame QC chưa quét của L4 |
| Số vòng 1 | **1** (s04f05 trong danh sách quét ban đầu còn `cho_kiem`) |
| Mục tiêu vòng 2 | 0 |
| Thay đổi sẽ thử ở vòng 2 | Khóa mẫu bằng seed 2405 và quét thêm toàn bộ frame thưa của L4, không chỉ 1 frame |

### Lỗi tìm thấy ở vòng 1 (L4, `audit_log_r1.csv`)

| Mã | Lượt K1 | Lượt K2 | Ghi chú |
| --- | ---: | ---: | --- |
| E2 đáy | 1 | 0 | tác giả đã sửa 28 hộp trước khi chuyển (changelog) |
| E3 kích thước | 2 | 0 | |
| E4 sai lớp | 0 | 1 | Cyclist → Pedestrian, mức nặng |
| E5 thiếu vật | 0 | 14 | người đi bộ ≤30 m, mức nặng |
| E6 hộp ma | 0 | 44 | lan can, bụi cây, tường, chính xe thu dữ liệu |
| E7 lệch tâm | 14 | 0 | 1 ca chờ phân xử (dời >1 m) |

Điểm yếu đo được: luật hình học ở K1 bỏ sót 59/59 lỗi E4/E5/E6. Các lỗi này chỉ bắt được khi đối chiếu camera.
