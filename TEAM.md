# TEAM · Day 24

- Mã nhóm: `T050-Cuboid-Chain`
- Lớp: `K5-L23`
- Dữ liệu: **Data-VF thật** đã được giải nén bằng mật khẩu `ai20k`; snapshot hiện tại là pre-label PointPillars, cần CVAT review trước khi coi là nhãn cuối.

Dùng mã thành viên `TV1`–`TV5` để tránh ghi nhầm tên thật. T là tác giả, K1 và K2 là hai người kiểm khác nhau. Vòng 2 giữ tác giả và đổi chỗ K1/K2.

| Phần việc | T | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | TV1 | TV2 | TV3 | TV3 | TV2 |
| L2 | TV2 | TV3 | TV4 | TV4 | TV3 |
| L3 | TV3 | TV4 | TV5 | TV5 | TV4 |
| L4 | TV4 | TV5 | TV1 | TV1 | TV5 |
| L5 | TV5 | TV1 | TV2 | TV2 | TV1 |

| Trách nhiệm | Thành viên |
| --- | --- |
| Guideline và mã lỗi | TV1 |
| Gom audit và snapshot | TV3 |
| Sprint script và đo recall/precision | TV2 |
| Nghiệm thu QC 5 và quyết định lô | TV4 |
| Báo cáo, trình bày và đóng gói | TV5 |

## Chỉ tiêu cá nhân

| Thành viên | Việc chính | Chỉ số vòng 1 → mục tiêu vòng 2 | Thay đổi thử ở vòng 2 |
| --- | --- | --- | --- |
| TV1 | Tác giả L1; duyệt guideline | lỗi E2 trên 10 hộp: 2 → ≤1 | luôn kiểm đáy ở Side trước khi lưu |
| TV2 | Tác giả L2; phụ trách `checks.py` | cờ không khớp trên 10 hộp: 2 → ≤1 | thêm R_HEADING và R_CENTER |
| TV3 | Tác giả L3; gom audit | thiếu mã lỗi: 1/10 → 0/10 | soát đủ mã, mức và bằng chứng trước khi bàn giao |
| TV4 | Tác giả L4; QA lead | frame QC chưa quét: 1 → 0 | khóa mẫu theo seed và quét thêm frame thưa |
| TV5 | Tác giả L5; báo cáo/đóng gói | thời gian xử lý: 12 → ≤10 phút/10 hộp | dùng checklist bàn giao trước khi zip |

Mỗi người ghi một việc đã làm và một thay đổi đã thử ở vòng 2 trong `member_report_v0.md` và `member_report_v1.md`. Các gói cá nhân trong `phan-cong/` chứa phần việc tương ứng và file `HƯỚNG DẪN.md`.
