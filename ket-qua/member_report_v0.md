# Báo cáo thành viên · vòng 1

| Thành viên | Phần việc | Pre-label thật | Trạng thái |
| ---------- | --------- | -------------: | ---------- |
| TV1        | L1        |     173 cuboid |            |
| TV2        | L2        |     183 cuboid |            |
| TV3        | L3        |     119 cuboid |            |
| TV4        | L4        |     151 cuboid |            |
| TV5        | L5        |     190 cuboid |            |

## TV3 · vòng 1

- Tác giả L3: sửa pre-label 13/119 hộp, xuất `r1_L3_T.csv`.
- K1 của L2 (tác giả TV2): 44 dòng audit lượt 2, xuất `r1_L2_K1.csv`.
- K2 của L1 (tác giả TV1): 28 dòng audit lượt 3, xuất `r1_L1_K2.csv`.
- Gom audit và snapshot: `audit_log_r1.csv` hiện chỉ có 72 dòng của TV3; snapshot của thành viên khác giữ bản gốc để họ thay bằng bản của mình.
- Cách phát hiện lỗi (review mô phỏng, không cần point cloud): E3 theo khoảng kích thước của `checks.py`; E1 khi hướng chéo >20° so với trục đường hoặc lật ~180° so với đa số frame của cùng vật đứng yên; E2 khi đáy lệch >0,30 m so với cùng vật ở frame khác (>0,50 m so với hộp lân cận nếu không nối được); E6 bằng `rule_overlap`.
- Chỉ số cá nhân: dòng audit thiếu mã lỗi/mức/bằng chứng = 0/72.
