# Phiếu tự kiểm cá nhân · Day 24 · TV5

| Ca | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Việc cần kiểm thêm hoặc hành động kế tiếp |
| --- | --- | --- | --- |
| Ảnh bãi xe · Hướng đầu | Hộp bị quay ngược đầu (E1). | Cụm đèn đỏ là đèn hậu. Mũi tên của hộp đang chỉ về phía đuôi xe. | Xác nhận đầu xe bằng camera rồi xoay hướng hộp về phía đầu. Giữ tâm và kích thước nếu đang khớp. |
| Sơ đồ · Đáy hộp | Hạ cả hộp xuống mặt đường (E2). | Hộp vẫn có chiều cao phù hợp nhưng có khe hở giữa đáy hộp và mặt đường. | Kiểm ở góc Side, dùng vị trí bánh xe chạm nền và cụm điểm để xác nhận trước khi lưu. |
| Sơ đồ · Kích thước và tâm | Nới cạnh hộp giữa (E3). Dời cả hộp bên phải về tâm xe (E7). | Hộp giữa có tâm đúng nhưng cắt vào hai đầu xe. Hộp bên phải đủ kích thước nhưng lệch khỏi thân xe. | Với phần xe bị che, xem thêm góc camera hoặc cụm điểm LiDAR trước khi chốt. |
| Ảnh Hội An | Gán `Pedestrian` cho người áo tím. | Người này đứng cạnh xe đạp, chân ở mặt đường và tay giữ tay lái để dắt xe. | Xem góc ngang để thấy rõ chân và vị trí của người so với yên xe. |
| Lô A | **Release** | Kiểm đủ mẫu và quét đủ frame. Có 3 lỗi chính trên 60 hộp, đúng ngưỡng 5%. Không phát hiện E5 và không còn ca chờ. | Ghi kết quả và ký giao lô. |
| Lô B | **Rework** | Lượt quét xác minh một người ở 22 m chưa có hộp. Đây là E5 nặng vì khoảng cách trong phạm vi 30 m. | Bổ sung hộp cho người bị bỏ sót, rồi kiểm lại nhãn và quét lại các frame liên quan. |
| Lô C | **Hold** | Có vật nghi bị bỏ sót, nhưng ảnh hiện tại chưa đủ để xác định. | Ghi frame và vị trí nghi thiếu. Xem thêm camera hoặc LiDAR để xác nhận vật và đo khoảng cách trước khi quyết định giao lô. |

**Một điều tôi sẽ đổi sau khi đối chiếu**

Khi thấy hộp lệch ở góc Top, tôi sẽ kiểm xem tâm đang lệch hay hộp đang quá nhỏ trước khi kéo cạnh. Trên L5, tôi sẽ xem thêm Side để kiểm đáy chạm mặt đường trước khi lưu.
