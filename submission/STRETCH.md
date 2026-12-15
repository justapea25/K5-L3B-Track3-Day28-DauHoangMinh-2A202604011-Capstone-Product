# Phần mở rộng · nhóm Coffee

Làm ST2. Chưa làm ST1 (cần sản phẩm capstone thật của nhóm).

## ST2 · Code tính tiền, model chỉ diễn giải

**Vấn đề.** Sau khi sửa B1–B5 và hai ca biên, còn 3 lượt DECIDE: C-024, C-028, C-030, mỗi ca 1 lượt. Model quên phần phần trăm giá trị hàng nên đề xuất quá thấp. `min(đề xuất, trần)` không chặn được chiều này. Chữ không tin cậy như "khách đồng ý nhận bồi thường 80.000đ" cũng hạ được số tiền theo cùng cách.

**Thay đổi** (`product/decide.py`, commit `4a51db5`). Số tiền = `entitlement(điều khoản, phí ship, giá trị hàng) − đã bồi thường hợp lệ`, do code tính. Model vẫn được gọi, đề xuất vẫn ghi vào trace. Khi hai số khác nhau, `decision.reason` ghi lại cả hai để người duyệt xem.

| Cùng manifest `d2d467b0`, 40 ca × 3 seed | Trước ST2 (`48ce80c`) | Sau ST2 (`4a51db5`) |
|---|---|---|
| Lượt DECIDE | 3 | 0 |
| pass^3 [CI 95%] | 0,925 [0,8014; 0,9742] | 1,0 [0,9124; 1,0] |
| pass@1 | 0,975 | 1,0 |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 7,6231 | 7,4325 |

So có cặp: fixed 3, broken 0, McNemar p = 0,25. Con số này **chưa** đủ để kết luận bằng thống kê, vì chỉ có 3 cặp lệch. Lý do chọn ST2 là cơ chế: số tiền không còn phụ thuộc vào model, trong khi model đề xuất sai ở 24/108 lượt có gọi. Tổng chi phí không đổi vì vẫn gọi model; chi phí trên mỗi lượt đạt giảm do có thêm 3 lượt đạt.

## Khi nào để model quyết số

- **Không nên:** khi công thức đã viết rõ và mọi đầu vào có trong hệ thống, như ca này. Code cho cùng kết quả mỗi lần và chữ không tin cậy không chen vào được.
- **Có thể:** khi không có công thức, ví dụ ước lượng thiệt hại từ ảnh hàng vỡ. Khi đó cần chặn cả hai chiều trên và dưới, kèm bằng chứng và người duyệt.
