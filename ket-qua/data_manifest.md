# Data-VF manifest · Day 24

## Kiểm tra đã thực hiện

| Hạng mục | Kết quả |
| --- | ---: |
| Sequence | 5 (`sequence_01` … `sequence_05`) |
| LiDAR mỗi sequence | 60 BIN |
| Tổng BIN | 300 |
| Camera mỗi sequence | 7 bộ camera, 60 ảnh/bộ |
| Tổng ảnh camera | 2.100 |
| Calibration | 5 `calib.json` |
| BIN rỗng/hỏng kích thước | 0 |

## Mapping phần việc

| Phần việc | Sequence | Frame dùng |
| --- | --- | --- |
| L1 | 01 | `s01f00`–`s01f05` |
| L2 | 02 | `s02f00`–`s02f05` |
| L3 | 03 | `s03f00`–`s03f05` |
| L4 | 04 | `s04f00`–`s04f05` |
| L5 | 05 | `s05f00`–`s05f05` |

Dữ liệu thô nằm ngoài hồ sơ nộp và không được đưa vào ZIP cá nhân. Data-VF chưa chứa cuboid annotation; cần chạy PointPillars/CVAT để thay các snapshot provisional trong `ket-qua/snapshots/`.
