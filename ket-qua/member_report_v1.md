# Báo cáo thành viên · vòng 2

Vòng 2 đã được lập lịch đổi K1/K2 trong [TEAM.md](../TEAM.md), nhưng chưa thể xác nhận kết quả khi chưa có CVAT review.

| Thành viên | Việc cần làm trước khi Release | Trạng thái |
| --- | --- | --- |
| TV1–TV5 | Review phần L tương ứng, ghi audit E1–E8, xuất snapshot K2 và ký QC5 | Chờ thực hiện |

Không dùng các file `r1_*`/`r2_*` hiện tại để tính gold/F1; chúng chỉ là bản sao pre-label để giữ cấu trúc hồ sơ.

## TV3 · vòng 2

- Tác giả L3: sửa pre-label 15/119 hộp theo guideline v1 (Side bắt buộc), xuất `r2_L3_T.csv`.
- K1 của L1 (tác giả TV1): 33 dòng audit lượt 2, xuất `r2_L1_K1.csv`.
- K2 của L2 (tác giả TV2): 50 dòng audit lượt 3, xuất `r2_L2_K2.csv`.
- Review mô phỏng, cùng luật và ngưỡng vòng 1; cột `co_bi_script_co` = 1 khi `checks.py` (R_SIZE/R_HEADING/R_OVERLAP) cũng gắn cờ.
- Thay đổi đã thử: soát đủ mã, mức và bằng chứng trước khi bàn giao; dòng thiếu mã lỗi 1/10 → 0/83.
