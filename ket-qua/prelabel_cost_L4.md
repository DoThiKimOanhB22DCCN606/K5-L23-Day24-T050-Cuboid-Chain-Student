# Chi phí pre-label · L4

`python scripts/prelabel.py cost snapshots/r0_L4.csv snapshots/r1_L4_K2.csv`

| Hạng mục | Số hộp |
| --- | ---: |
| Pre-label PointPillars | 151 |
| Sau K2 vòng 1 | 121 |
| Giữ nguyên | 91 |
| Sửa (IoU < 0,7, yaw > 30°, đáy > 0,2 m hoặc một chiều > 15%) | 15 |
| Xóa | 45 |
| Thêm | 15 |

Chi phí sửa = 0,3 × 45 + 1 × 15 + 0,5 × 15 = **36,0**, so với vẽ tay 121 → tiết kiệm **70,2%**.

Ghi chú: 44 trong 45 hộp xóa là hộp ma (lan can, bụi cây, tường, chính xe thu dữ liệu). Hộp còn lại tính là xóa + thêm vì đổi lớp Cyclist → Pedestrian. 14 hộp thêm là người đi bộ ở trạm xăng.
