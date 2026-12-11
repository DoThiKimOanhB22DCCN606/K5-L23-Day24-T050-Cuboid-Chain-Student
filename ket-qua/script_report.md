# Script Report · `checks.py` (`T050-Cuboid-Chain · TV2`)

## 1. Các luật trong `ket-qua/checks.py` (7 luật)

| Luật | Mã lỗi | Mô tả điều kiện kiểm tra |
| --- | --- | --- |
| `R_DAY` | `E2` | Luật mẫu: độ lệch đáy `|bottom - ground_z| > 0,30 m` so với `ground_z` lân cận |
| `R_SIZE` | `E3` | Luật mẫu: `l`, `w`, `h` nằm ngoài khoảng lớp `SIZES ± 15%` |
| `R_PTS` | `E6` | Luật mẫu: số điểm LiDAR trong hộp `< 5` |
| `R_HEADING` | `E1` | **Mới (`CR-01`):** lệch trục PCA thân xe (`span > 2,2 m`, `eig_ratio > 3,5`, lệch `> 30°`) hoặc ngược dòng `> 135°` với `≥ 2` xe cùng làn (thay cho ngưỡng cũ `abs(yaw) > 2,8` vốn gây 965 cờ nhầm) |
| `R_CENTER` | `E7` | **Mới (`CR-01`):** trung điểm cụm điểm vật trên mặt đường lệch tâm hộp `> 0,55 m` theo `u` hoặc `> 0,40 m` theo `v` và tràn mép hộp |
| `R_OVERLAP` | `E6` | **Mới:** hộp ma trùng gốc ego (`d < 2,2 m`) hoặc chồng lấn BEV-IoU `> 0,08` |
| `R_OCCLUSION` | `E8` | **Mới:** kiểm tra nhất quán cờ `occluded` theo số điểm LiDAR và che khuất góc nhìn |

## 2. Kết quả đo trên hồ sơ nhóm (`scripts/script_eval.py`)

Chạy trên đủ 10 snapshot `_T` và `_K1` của cả 5 phần việc `L1`–`L5` (đã gom audit `TV2`, `TV3`, `TV4`):

- **Vòng 1 (`script_eval_r1.json`):** `audit_so_duoc = 259` (cộng `15` ca `E5` ngoài mẫu không có `box_id`), `co = 841`, `khop = 157` → **Recall = `0,606` (157/259)**, **Precision tối thiểu = `0,187` (157/841)** (tăng mạnh so với `0,373` / `0,019` trước khi sửa `R_HEADING` và `R_CENTER`).
- **Vòng 2 (`script_eval_r2.json`):** `audit_so_duoc = 224` (cộng `1` ca `E5` ngoài mẫu), `co = 748`, `khop = 157` → **Recall = `0,701` (157/224)**, **Precision tối thiểu = `0,210` (157/748)**.

### Theo mã lỗi

| Mã lỗi | Audit R1 | Cờ R1 | Khớp R1 | Recall R1 | Prec. min R1 | Audit R2 | Cờ R2 | Khớp R2 | Recall R2 | Prec. min R2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `E1` | 39 | 23 | 2 | 0,051 (2/39) | 0,087 (2/23) | 46 | 23 | 2 | 0,043 (2/46) | 0,087 (2/23) |
| `E2` | 120 | 397 | 103 | 0,858 (103/120) | 0,259 (103/397) | 128 | 345 | 112 | 0,875 (112/128) | 0,325 (112/345) |
| `E3` | 6 | 8 | 6 | 1,000 (6/6) | 0,750 (6/8) | 4 | 5 | 4 | 1,000 (4/4) | 0,800 (4/5) |
| `E4` | 1 | 0 | 0 | 0,000 (0/1) | `null` (0/0) | 0 | 0 | 0 | — | — |
| `E6` | 62 | 97 | 24 | 0,387 (24/62) | 0,247 (24/97) | 28 | 90 | 22 | 0,786 (22/28) | 0,244 (22/90) |
| `E7` | 31 | 63 | 22 | 0,710 (22/31) | 0,349 (22/63) | 18 | 43 | 17 | 0,944 (17/18) | 0,395 (17/43) |
| `E8` | 0 | 253 | 0 | `null` (0/0) | 0,000 (0/253) | 0 | 242 | 0 | `null` (0/0) | 0,000 (0/242) |

### Theo luật

| Luật | Cờ R1 | Khớp R1 | Precision R1 | Cờ R2 | Khớp R2 | Precision R2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `R_CENTER` | 63 | 22 | 0,349 (22/63) | 43 | 17 | 0,395 (17/43) |
| `R_DAY` | 397 | 103 | 0,259 (103/397) | 345 | 112 | 0,325 (112/345) |
| `R_HEADING` | 23 | 2 | 0,087 (2/23) | 23 | 2 | 0,087 (2/23) |
| `R_OCCLUSION` | 253 | 0 | 0,000 (0/253) | 242 | 0 | 0,000 (0/242) |
| `R_OVERLAP` | 71 | 20 | 0,282 (20/71) | 61 | 15 | 0,246 (15/61) |
| `R_PTS` | 26 | 4 | 0,154 (4/26) | 29 | 7 | 0,241 (7/29) |
| `R_SIZE` | 8 | 6 | 0,750 (6/8) | 5 | 4 | 0,800 (4/5) |

### Giải thích các giá trị `null` và cờ không khớp

- **`E4` có `precision_toi_thieu = null` (`0/0`):** `checks.py` chỉ kiểm tra hình học/điểm LiDAR, chưa có bộ phân loại ngữ nghĩa để tách nhầm lớp `Cyclist`/`Pedestrian` hoặc `Car`/`Bus`.
- **`E8` có `recall = null` (`0/0`):** Hiện audit gom từ `TV2`, `TV3`, `TV4` chưa ghi dòng lỗi thuộc tính `E8`, trong khi `R_OCCLUSION` vẫn phát ra `253` (R1) / `242` (R2) cờ gợi ý rà soát thuộc tính che khuất.
- **Cờ không khớp ở các phần chưa review đủ lượt (`L1_T`, `L3_K1`, `L5_T/K1`):** Các snapshot còn giữ pre-label gốc khiến `R_DAY` và `R_OVERLAP` phát hiện nhiều lỗi `E2`/`E6` thật chưa có dòng audit đối ứng (khi `TV1` và `TV5` cập nhật audit, precision tối thiểu sẽ tăng tương ứng).

## 3. Ví dụ cờ đúng và cờ nhầm đã đối chiếu (`flags_eval_r1.csv`)

- **Cờ đúng:**
  1. `R_HEADING` (`s01f00 p17`, `E1`): hộp quay ngược `180°` so với dòng xe cùng làn, xác nhận trên camera sau `cam09`.
  2. `R_DAY` (`s01f00 p15`, `E2`): đáy hộp lệch mặt đường `> 0,30 m` trên `ground_z`.
  3. `R_OVERLAP` (`s01f05 p15`, `E6`): hộp trùng lặp BEV-IoU với `p28`, được `TV2` xác minh xóa ở `r1_L1_K1`.
- **Cờ nhầm (`khop_audit = 0`):**
  1. `R_HEADING` (`s01f01 p21`, `E1`): xe đang rẽ qua giao lộ (`292,2°`) khác hướng các xe chạy thẳng.
  2. `R_PTS` (`s05f00 p18`, `E6`): xe con thật ở `32,3 m` bị che khuất (`occluded=1`) nên chỉ có `3` điểm LiDAR.
