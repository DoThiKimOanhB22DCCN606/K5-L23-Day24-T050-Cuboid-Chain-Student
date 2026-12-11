# Quyết định QC5

## Kết luận: **Hold**

- Data-VF và pre-label PointPillars đã có.
- Mẫu QC5 gồm 60 cuboid ứng viên, nhưng tất cả đang `cho_kiem`.
- Chưa có snapshot sau K1/K2, audit xác minh, quét E5 hoặc gold report.

Theo quy định, không được Release khi thiếu bằng chứng phạm vi và chưa có kiểm chéo. Sau khi hoàn tất CVAT T → K1 → K2, lấy mẫu lại từ `r2_*_K2.csv` rồi quyết định Release/Rework.
