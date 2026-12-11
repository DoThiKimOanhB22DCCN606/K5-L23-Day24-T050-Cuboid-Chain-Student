# Guideline v0 · Day 24

## Quy ước chung

Chỉ dùng 5 lớp `Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`. Cuboid Shape phải có tâm, đáy chạm mặt đường, kích thước theo mét và yaw theo hướng đầu xe từ camera. Mọi ca chưa đủ bằng chứng ghi `cho` và chuyển Coach.

| Rule ID | Tiêu chí đo được | Mã lỗi | Mức |
| --- | --- | --- | --- |
| R-GEO-01 | yaw lệch 30–90° là lệch hướng; >90° là ngược đầu | E1 | chính/nặng |
| R-GEO-02 | đáy lệch mặt đường quá 0,30 m | E2 | chính |
| R-GEO-03 | một trong dài/rộng/cao lệch quá 15% hoặc ngoài khoảng lớp | E3 | chính |
| R-CLS-01 | nhầm Car/Truck, Bus/Truck hoặc Pedestrian/Cyclist | E4 | chính/nặng |
| R-COV-01 | vật đủ điểm trong bán kính ≤50 m không có hộp; ≤30 m là nặng | E5 | chính/nặng |
| R-GEO-04 | hộp không có vật thật hoặc trùng mặt đất | E6 | chính |
| R-GEO-05 | tâm lệch cụm điểm rõ, thường >0,30 m | E7 | chính |
| R-ATTR-01 | cờ `occluded` không khớp che khuất 15–20% | E8 | nhẹ |

Trình tự kiểm: camera xác định lớp/hướng → Side kiểm đáy → Front kiểm kích thước/tâm → LiDAR kiểm điểm → lưu snapshot và audit ngay.
