# Báo cáo thành viên · vòng 2

Vòng 2 đã được lập lịch đổi K1/K2 trong [TEAM.md](../TEAM.md), nhưng chưa thể xác nhận kết quả khi chưa có CVAT review.

| Thành viên | Việc cần làm trước khi Release | Trạng thái |
| --- | --- | --- |
| TV3 | Tác giả L3; K1 L1, K2 L2 (vòng 2) | Đã xong (`r2_L3_T`, `r2_L1_K1`, `r2_L2_K2`, 83 dòng audit) |
| TV4 | Tác giả L4; K1 L2, K2 L3 (vòng 2); QC5 | Đã xong L4 và QC5 (Hold); chưa có `r2_L2_K1`, `r2_L3_K2` |
| TV1, TV2, TV5 | Review phần L tương ứng, ghi audit E1–E8, xuất snapshot K2 | Chờ thực hiện |

Snapshot còn trùng `r0` (chưa review) không dùng để tính gold/F1: `r*_L3_K1`, `r*_L3_K2` (chờ TV4/TV5) và các phần của TV1, TV2, TV5.

## TV3 · vòng 2

- Tác giả L3: sửa pre-label 15/119 hộp theo guideline v1 (Side bắt buộc), xuất `r2_L3_T.csv`.
- K1 của L1 (tác giả TV1): 33 dòng audit lượt 2, xuất `r2_L1_K1.csv`.
- K2 của L2 (tác giả TV2): 50 dòng audit lượt 3, xuất `r2_L2_K2.csv`.
- Review mô phỏng, cùng luật và ngưỡng vòng 1; cột `co_bi_script_co` = 1 khi `checks.py` (R_SIZE/R_HEADING/R_OVERLAP) cũng gắn cờ.
- Thay đổi đã thử: soát đủ mã, mức và bằng chứng trước khi bàn giao; dòng thiếu mã lỗi 1/10 → 0/83.

## TV4 · vòng 2

| Mục | Nội dung |
| --- | --- |
| Thay đổi đã thử | Bốc mẫu QC5 theo seed 2405 (`qc5_sample.py`, tái lập được); quét cả 6 frame L4 ≤30 m để tìm người/xe thiếu hộp, đối chiếu camera |
| Chỉ số | Frame QC chưa quét của L4 |
| Vòng 1 → vòng 2 | 1 → **0** (6/6 frame đã quét) |
| Mức đạt mục tiêu | (0 − 1) / (0 − 1) = **100%** |

### Vòng 2 trên L4 (`audit_log_r2.csv`, K1/K2 đổi chỗ)

- Tác giả sửa 1 đáy (E2). K1 tìm 2 E7: 1 đã sửa, script bắt được 1/2. K2 không thấy lỗi mới.
- Số lỗi giảm từ 76 dòng audit (vòng 1) xuống 2 (vòng 2) trên cùng 6 frame.

### QC5 (vai QA lead)

Quyết định **Hold**, xem [decision.md](decision.md): mẫu L4 có 10 hộp đạt và 2 hộp chờ phân xử. 48 hộp mẫu của các phần việc khác chờ review vòng 2.
