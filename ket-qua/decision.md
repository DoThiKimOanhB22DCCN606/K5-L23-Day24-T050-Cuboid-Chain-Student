# Quyết định QC5 · T050-Cuboid-Chain

## Kết luận: **Hold**

Lý do theo thứ tự luật mục 8.5:

1. Không có lỗi nặng đã xác minh trong mẫu, không có E5 nặng đã xác minh trong lượt quét → chưa phải Rework.
2. **Thiếu hạn ngạch mẫu cuboid**: mới kiểm 10/60 hộp (chỉ L4). L1, L2, L3, L5 có `r2_L<n>_K2.csv` vẫn trùng bản pre-label, chưa qua T → K1 → K2, nên 48 hộp mẫu của các phần này để `cho_kiem`. Chưa có danh sách frame khó do Coach chỉ định (cần ≥6 hộp).
3. **Còn ca chờ phân xử**: 2 hộp trong mẫu L4 và 5 phát hiện quét frame L4 (`cho_phan_xu`).

## Lô đã khóa

| Mục | Giá trị |
| --- | --- |
| Phạm vi | 5 phần việc × 6 frame = 30 frame (`s01f00`–`s05f05`) |
| Bộ snapshot v1 | `r2_L<n>_K2.csv` của L1–L5; SHA256 (16 ký tự đầu) `01fe8166c9b7dee8` |
| Seed mẫu | `2405` — chạy lại: `python qc5_sample.py --seed 2405 ...` |
| Guideline | v1 |

## Số liệu nhập Phiếu QC 5

| Mẫu cuboid | Cả nhóm | Riêng L4 |
| --- | ---: | ---: |
| Hộp bốc mẫu (≤50 m) | 60 (12 × 5) | 12 |
| Hộp đã kiểm, có kết luận | 10 | 10 |
| Lỗi nặng / chính / nhẹ | 0 / 0 / 0 | 0 / 0 / 0 |
| Chờ phân xử | 2 (+48 chưa kiểm) | 2 |
| Dải 30–50 m trong mẫu | có | 4 hộp |
| Truck/Bus | không có trong bộ snapshot | — |

| Quét frame | Cả nhóm | Riêng L4 |
| --- | ---: | ---: |
| Frame trong danh sách | 10 | 6 |
| Frame đã quét | 6 | 6 |
| Frame có E5 xác minh (sau v1) | 0 | 0 |
| Phát hiện chờ phân xử | 5 | 5 |

Phiếu `docs/qc5.html` với các số trên cho **Hold – Chưa đủ hạn ngạch mẫu cuboid**.

## Kết quả riêng phần việc L4

- Review vòng 1 sửa 151 pre-label còn 121 hộp: xóa 44 hộp ma (E6), thêm 14 Pedestrian bị bỏ sót (E5, ≤30 m), đổi 1 Cyclist→Pedestrian (E4), hạ/nâng đáy 29 hộp (E2), dời tâm 14 hộp (E7), sửa kích thước 2 hộp (E3).
- Chi phí sửa pre-label: 36,0 so với vẽ tay 121 → tiết kiệm 70,2%.
- 2 hộp chờ phân xử: `s04f03/p21` (camera bị xe đỗ sát che, LiDAR gợi ý dời >1 m) và `s04f05/p9` (sau lan can, điểm thưa).
- 5 phát hiện quét frame chờ phân xử: các cụm điểm cao 1,4–2 m ở 15–27 m phía trái xe, camera bị che. Không thêm hộp khi chưa có bằng chứng. Nếu Coach xác nhận là người, đó là E5 nặng → **Rework** cho L4.

## Việc tiếp theo

1. TV1, TV2, TV3, TV5 hoàn tất T → K1 → K2 vòng 2 cho phần việc của mình rồi khóa `r2_L<n>_K2.csv`.
2. Chạy lại `qc5_sample.py` với seed 2405 (mẫu L4 giữ nguyên nếu snapshot L4 không đổi), kiểm 48 hộp còn lại và quét frame thưa nhất của mỗi phần.
3. Coach phân xử 2 hộp + 5 phát hiện L4; Coach chỉ định frame khó để lấy ≥6 hộp bẫy.
4. Nhập lại tổng vào `docs/qc5.html` và cập nhật quyết định.
