# Quyết định QC5 · T050-Cuboid-Chain

## Kết luận: **Hold**

Trạng thái bàn giao cuối buổi là **Hold**. Trong 62 hộp lấy mẫu, 8 hộp đạt, 5 hộp sai, 3 hộp chờ phân xử và 46 hộp chưa có kết luận. Báo cáo Gold chờ số liệu Coach công bố trên bộ K2 đã khóa.

Lý do theo thứ tự luật mục 8.5:

1. Không có lỗi nặng đã xác minh trong mẫu, không có E5 nặng đã xác minh trong lượt quét → chưa phải Rework.
2. **Chưa đủ kết quả kiểm**: mẫu có 62 hộp, trong đó 13 hộp có kết luận và 46 hộp còn `cho_kiem`. Chưa có danh sách frame khó do Coach chỉ định (cần ≥6 hộp).
3. **Còn ca chờ phân xử**: 3 hộp trong mẫu (2 ở L4, 1 ở L2) và 5 phát hiện quét frame L4 (`cho_phan_xu`).

## Bộ snapshot đã khóa

| Mục | Giá trị |
| --- | --- |
| Phạm vi | 5 phần việc × 6 frame = 30 frame (`s01f00`–`s05f05`) |
| Bộ snapshot v1 | Nhóm xác nhận khóa `r2_L<n>_K2.csv` của L1–L5 tại commit `28aa340`. Tổng 662 hộp. SHA256 của bộ `3a43a0851ce9d214942d1837067fc59d052447e846585632f24c251f723373ab`. |
| Seed mẫu | `2405` — chạy lại: `python qc5_sample.py --seed 2405 ...` |
| Guideline | v1 |

## Số liệu nhập Phiếu QC 5

| Mẫu cuboid | Cả nhóm | Riêng L4 |
| --- | ---: | ---: |
| Hộp bốc mẫu (≤50 m) | 62 (60 theo hạn ngạch và 2 hộp Truck/Bus bổ sung) | 12 |
| Hộp đã kiểm, có kết luận | 13 | 8 |
| Lỗi nặng / chính / nhẹ | 0 / 5 / 0 | 0 / 0 / 0 |
| Chờ phân xử | 3 (+46 chưa kết luận) | 2 (+2 chưa kiểm) |
| Dải 30–50 m trong mẫu | có | 4 hộp |
| Truck/Bus | có trong mẫu cập nhật | — |

| Quét frame | Cả nhóm | Riêng L4 |
| --- | ---: | ---: |
| Frame trong danh sách | 10 | 6 |
| Frame đã quét | 6 | 6 |
| Frame có E5 xác minh (sau v1) | 0 | 0 |
| Phát hiện chờ phân xử | 5 | 5 |

QC5 vẫn **Hold** do số hộp có kết luận chưa đủ và còn ca chờ phân xử.

Đã sàng lọc ảnh camera và số điểm LiDAR của 50 hộp còn lại. Đối chiếu chi tiết camera và BEV xác nhận thêm một lỗi sai lớp E4 (`QC-001`) và ba hộp thừa E6 (`QC-026`, `QC-031`, `QC-035`). Tổng cộng 5 lỗi chính trong mẫu 62 hộp, tương đương 8,1% ngay cả khi các hộp còn lại đều đạt. Khi đủ điều kiện đánh giá mẫu, tỷ lệ này vượt ngưỡng Rework 5%.

`checks.py` đã sàng lọc bộ K2 đã khóa. Trong 52 hộp chờ kiểm, 22 hộp có cờ cần ưu tiên đối chiếu: L1 có 2, L2 có 8, L3 có 8, L4 có 1 và L5 có 3. Kết luận QC5 cần đối chiếu cả các hộp không có cờ.

Đã xem ảnh camera của 22 hộp ưu tiên. Đối chiếu thêm LiDAR xác nhận lỗi E6 tại `QC-032` (`s03f03/p14`). Hộp phủ dải cây và mép đường trên Cam07, và điểm LiDAR trong hộp nằm dọc mép đường. `QC-018` chuyển sang chờ phân xử vì chỉ có 2 điểm LiDAR và cả Cam05 lẫn Cam06 đều bị xe gần che.

## Kết quả riêng phần việc L4

- Review vòng 1 sửa 151 pre-label còn 121 hộp: xóa 44 hộp ma (E6), thêm 14 Pedestrian bị bỏ sót (E5, ≤30 m), đổi 1 Cyclist→Pedestrian (E4), hạ/nâng đáy 29 hộp (E2), dời tâm 14 hộp (E7), sửa kích thước 2 hộp (E3).
- Chi phí sửa pre-label: 36,0 so với vẽ tay 121 → tiết kiệm 70,2%.
- 2 hộp chờ phân xử: `s04f03/p21` (camera bị xe đỗ sát che, LiDAR gợi ý dời >1 m) và `s04f05/p9` (sau lan can, điểm thưa).
- 5 phát hiện quét frame chờ phân xử: các cụm điểm cao 1,4–2 m ở 15–27 m phía trái xe, camera bị che. Không thêm hộp khi chưa có bằng chứng. Nếu Coach xác nhận là người, đó là E5 nặng → **Rework** cho L4.

## Việc tiếp theo

1. Đối chiếu 46 hộp chưa có kết luận trong mẫu hiện tại và quét frame thưa nhất của mỗi phần. Nếu bộ K2 thay đổi, lấy lại mẫu với seed 2405 trước khi kiểm.
3. Coach phân xử 2 hộp + 5 phát hiện L4; Coach chỉ định frame khó để lấy ≥6 hộp bẫy.
4. Nhập lại tổng vào `docs/qc5.html` và cập nhật quyết định.
