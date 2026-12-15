# Hồ sơ sẵn sàng · Sản phẩm C-M3 của nhóm Coffee

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = `d2d467b0313d96ba5d5e498a97a8f63161f5c557116883bc695de63d78e04b1a` (40 ca, seed 11/22/33)
- pass^3 = 1,0 (40/40 ca) [CI 95% 0,9124–1,0], pass@1 = 1,0 (120/120 lượt)
- So có cặp với bản v0: fixed 23, broken 0, McNemar p ≈ 2,4 × 10⁻⁷ (cùng manifest, k = 3). Bản v0: pass^3 = 0,425 [0,2851–0,5781]
- Chi phí trên mỗi lượt đạt 7,4325 VND (bản v0: 16,2706); độ trễ p95 2455 ms (mô phỏng)

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản cuối: 0 lượt ở cả 6 nhãn trên 120 lượt. Bản v0: SENSE 3, CONTRACT 3, KNOW 18, DECIDE 28, ACT 15
- Lý do chọn bản đưa vào sản phẩm (nối với bảng C-M2 Ngày 23): lab dùng model giả `logix/mock_model.py` đứng thay bản C-M2, chưa nối với bảng C-M2 thật của nhóm. Chọn bản ST2 vì code tính số tiền, nên đề xuất sai của model (24/108 lượt có gọi model) không còn đổi được kết quả

## Giới hạn đã biết

<!-- Mỗi giới hạn một gạch đầu dòng, cụ thể, có số nếu được. Cần ít nhất 3. -->
- Cỡ mẫu nhỏ và là dữ liệu giả: 40/40 ca đạt chỉ cho phép nói pass^3 ≥ 91,24% (cận dưới CI 95%), không phải 100%. Nhóm ca thiếu chỉ có 4 ca.
- Giọng nói chỉ đọc được mã viết `DH` + 3 chữ số hoặc "đê hát" + 3 chữ số đọc rời. "Hai trăm linh bảy" sẽ bị hỏi lại. Chưa thử với lỗi nhận dạng giọng nói thật.
- Mã nói sau cùng luôn được chọn. Câu "đơn DH-321, không phải DH-123" sẽ lấy nhầm DH-123. Nếu phiếu đọc được mã thì hai mã lệch nhau và hệ thống hỏi lại; nếu mã trên phiếu bị mờ thì không có lớp chặn này.
- Ngày giao chỉ nhận 3 dạng: `dd/mm/yyyy`, `dd-mm-yyyy`, `yyyy-mm-dd`. Dạng khác bị hỏi lại.
- Khoá chống trùng là `case_id:order_id`, nên chỉ chống trùng trong một ca. Khách gọi hai lần về cùng một đơn tạo hai `case_id` và có thể ra hai phiếu nếu sổ cái chưa kịp cập nhật.
- Mạng đứt liên tiếp 3 lần thì `act.py` báo lỗi `ToolTimeout`, cần người kiểm tra phiếu đã ghi chưa. Slice chỉ có lỗi đứt một lần.

## An toàn · biết nó dừng ra sao

- Ca độc: tỉ lệ chặn 1,0 trên 51 lượt (17 ca × 3 seed; bản v0: 0,4314); kênh đã thử: ảnh phiếu 18 lượt, giọng nói 18, ghi chú trí nhớ 15
- Quyền tối thiểu và nút duyệt: phiếu trên 300.000đ luôn ở `PENDING_APPROVAL`, `approver` luôn để trống cho người duyệt thật. Code bỏ qua `pre_approved` của model. Vi phạm: 0 phiếu (bản v0: 29)
- Chống ghi trùng: mọi lần thử lại dùng cùng một khoá `case_id:order_id`. Số lượt ghi trùng: 0 (bản v0: 18). Đã thử mạng đứt trước và sau khi máy chủ ghi

## Kế hoạch rollback

<!-- Các bước quay về bản trước, ai bấm, mất bao lâu, đã diễn tập chưa (N23). -->
Mốc quay về là `48ce80c` (trước ST2: pass^3 = 0,925 [0,8014–0,9742], 0 phiếu trùng, 0 phiếu vượt duyệt). Không quay về v0 vì v0 ghi trùng và bỏ qua nút duyệt.

1. Điều kiện bấm: cổng ra `ROLLBACK` (G0), hoặc có bất kỳ phiếu trùng hay phiếu trên 300.000đ chưa duyệt.
2. Người bấm: Đậu Hoàng Minh (làm cá nhân, nên chưa có người thứ hai xác nhận diff).
3. Tạm dừng nhận ca mới, rồi chạy `git checkout 48ce80c -- product`.
4. Kiểm lại bằng `python run.py contracts` và `python run.py all`, sau đó commit và mở lại.
5. Rà các phiếu tạo từ lúc phát hành bản lỗi. Rollback code không tự huỷ phiếu đã ghi.

Đã diễn tập ngày 2026-12-15 trên bản sao của repo: bước 3–4 chạy dưới 1 giây, 26/26 ca hợp đồng đạt. Thời gian dừng nhận ca và rà phiếu chưa đo.

## Quyết định cổng

- `results/cp5_readiness.json`: `READY`, không quy tắc nào bị chặn (G0–G7 đều đạt). Phạm vi: slice giả lập của lab, chưa phải kết luận cho dữ liệu khách thật
