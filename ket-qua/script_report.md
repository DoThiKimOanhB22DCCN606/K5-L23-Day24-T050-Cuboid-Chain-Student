# Script report · pre-label stage

`checks.py` đã được chạy với point cloud Data-VF thật. Vì audit K1/K2 chưa có dòng xác minh nên recall/precision chính thức là `null`, không được dùng các cờ model như kết luận lỗi.

| Vòng | Audit xác minh | Trạng thái |
| --- | ---: | --- |
| 1 | 0 | Chờ CVAT T → K1 → K2 |
| 2 | 0 | Chờ CVAT T → K1 → K2 |

Sau khi K1/K2 hoàn tất, chạy lại `script_eval.py` trên snapshot T/K1 và cập nhật bảng này.
