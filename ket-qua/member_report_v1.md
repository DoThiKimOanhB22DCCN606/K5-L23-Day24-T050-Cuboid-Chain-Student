# Báo cáo thành viên · vòng 2

Vòng 2 đã được lập lịch đổi K1/K2 trong [TEAM.md](../TEAM.md), nhưng chưa thể xác nhận kết quả khi chưa có CVAT review.

| Thành viên | Việc cần làm trước khi Release | Trạng thái |
| --- | --- | --- |
| TV2 | Tác giả L2; K2 L1, K1 L5 (vòng 2); phụ trách `checks.py` | Đã xong (`r2_L2_T`, `r2_L1_K2`, `r2_L5_K1`, 140 dòng audit, `checks.py` 7 luật) |
| TV3 | Tác giả L3; K1 L1, K2 L2 (vòng 2) | Đã xong (`r2_L3_T`, `r2_L1_K1`, `r2_L2_K2`, 83 dòng audit) |
| TV4 | Tác giả L4; K1 L2, K2 L3 (vòng 2); QC5 | Đã xong L4 và QC5 (Hold); chưa có `r2_L2_K1`, `r2_L3_K2` |
| TV1 | Review L1, ghi audit E1–E8, xuất snapshot K2 của các lượt được giao | Chờ xác nhận |
| TV5 | Tác giả L5, báo cáo và đóng gói | Đã có bản T, K1 và K2 từ CVAT task 29. Bản K2 có 81 hộp và đã được người dùng xác nhận |

Các snapshot còn trùng `r0` (`r*_L1_T`, `r*_L3_K1/K2`, `r*_L4_K1`) cần review trước khi dùng để tính Gold/F1. L5 đã cập nhật K1 và K2 từ task 29. Hai hộp `s05f01/3103` và `s05f05/3230` vẫn chờ phân xử và được giữ nguyên trong K2.

## TV5 · tác giả L5 vòng 2

- Bản `r2_L5_T.csv` có 81 cuboid trên sáu frame. Dùng Side để đối chiếu mặt đường trên `s05f04`, hạ đáy hộp `3180` từ −1,43 m xuống −1,72 m, giữ nguyên mặt nóc.
- Chạy `checks.py` trên cùng 81 hộp trước và sau chỉnh sửa. Số cờ giảm từ 24 xuống 23 vì hộp `3180` hết cờ E2. Các cờ khác tiếp tục được đối chiếu trong lượt kiểm.
- Chưa ghi thời gian thực tế trên 10 hộp. Mục tiêu cá nhân vẫn là tối đa 10 phút trên 10 hộp.

## TV2 · vòng 2

- Tác giả L2 (`r2_L2_T.csv`, `173` hộp): áp dụng `guideline_v1.md`, loại thêm hộp ma bụi cây/bờ cỏ tại `s02f00` (`x > 28 m`), căn đáy chạm đường và chỉnh tâm `Bus`/`Car` trên các hộp ngoài danh sách lượt 3 của `TV3`.
- K1 của L5 (`r2_L5_K1.csv`, `178` hộp): ghi `79` dòng audit lượt 2 kèm cờ `co_bi_script_co`.
- K2 của L1 (`r2_L1_K2.csv`, `159` hộp): ghi `61` dòng audit lượt 3 (`E2`, `E6`, `E7`, `E3` và bổ sung `E5` `Truck` tại `s01f05`).
- Cải thiện `checks.py` (`script_eval_r1.json` → `script_eval_r2.json`):
  - **Recall tổng:** `0,606` (157/259) → **`0,701` (157/224)**.
  - **Precision tối thiểu:** `0,187` (157/841) → **`0,210` (157/748)** (so với bản starter cũ `0,018` trên `origin/main` đã tăng gấp **11,7×**).
  - **`R_CENTER`:** recall `E7` tăng `0,710` → **`0,944` (17/18)**, precision `0,349` → **`0,395` (17/43)**; **`R_DAY`:** precision `0,259` → **`0,325`**.
- Sau khi `TV1` và `TV5` đẩy đủ snapshot và audit phần của mình, `TV4` sẽ chạy lại `qc5_sample.py` và cập nhật quyết định QC5 từ `Hold` sang `Release`/`Rework`.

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
