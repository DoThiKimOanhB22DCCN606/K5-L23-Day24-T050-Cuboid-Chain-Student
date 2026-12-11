# Pre-label thật · PointPillars

- Nguồn: `data/Data-VF/`, 30 frame L1–L5.
- Tổng pre-label: **816 cuboid**.
- Mỗi frame đã chạy qua PointPillars CPU với cấu hình mặc định của repo Day 14.
- Phân bố theo phần việc: L1=173, L2=183, L3=119, L4=151, L5=190.
- Các lớp và số hộp theo phần việc:

| Phần việc | Car | Cyclist | Pedestrian | Tổng |
| --- | ---: | ---: | ---: | ---: |
| L1 | 143 | 24 | 6 | 173 |
| L2 | 131 | 46 | 6 | 183 |
| L3 | 112 | 7 | 0 | 119 |
| L4 | 130 | 14 | 7 | 151 |
| L5 | 138 | 49 | 3 | 190 |

`r0_*` đã dùng pre-label thật. `r1_*` và `r2_*` hiện giữ nguyên bản pre-label để giữ cấu trúc hồ sơ, nhưng **chưa phải kết quả K1/K2** vì chưa có CVAT review. Không dùng các file này để tính gold/F1.
