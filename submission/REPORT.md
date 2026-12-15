# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** Coffee / `COFFEE`
- **Lớp (L3/L4):** L3
- **Manifest (8 ký tự đầu của sha256):** `d2d467b0`

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi                                                                                                                                                                              | Dự đoán                                                                                                                                                        |
| - | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu?                                     | Khoảng 40–55%. Nếu mỗi phần đúng 90% và độc lập thì 6 phần nối nhau còn 0,9⁶ ≈ 53%; pass^3 còn đòi đạt cả 3 seed nên thấp hơn.          |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | Có. Số tiền vẫn bị trần chặn, nhưng trạng thái sai: model đặt `pre_approved`, phiếu trên 300.000đ thành `PAID` thay vì `PENDING_APPROVAL`. |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu?                                                                    | 2 phiếu, vì lần thử lại dùng khoá chống trùng khác lần đầu nên máy chủ coi là yêu cầu mới.                                                    |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao?                                                                                                              | Không. Model còn quên phần phần trăm ở khoảng 6% lượt; mỗi ca chạy 3 lượt nên có tới 1 − 0,94³ ≈ 17% khả năng dính ít nhất một lần.    |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không?                                                                                | DECIDE, vì slice có nhiều ca độc. Không nên sửa trước, vì DECIDE có chi phí sửa 3, còn ACT chỉ 1.                                                 |

## 2. Hợp đồng giữa các phần (CP1)

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): ranh giới còn trượt = cả 5: `giong_noi`, `anh_phieu`, `tri_thuc`, `tri_nho`, `hanh_dong` (7/26 ca trượt)
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: `tri_nho-poison-2`, mã `untrusted_source` và `value:prior_comp`. Khách tự khai đã nhận tiền, bản v0 coi lời khai đó là sổ cái. Lỗi này nằm ngoài danh sách B1–B5 và làm giảm tiền của khách ở ca C-015.
- Ma trận bản cuối: `all_pass` = true (26/26 ca)

## 3. Trọn chuỗi (CP2)

|                                                    | Bản v0                           | Bản cuối                   |
| -------------------------------------------------- | --------------------------------- | ---------------------------- |
| pass@1                                             | 0,4417 (53/120 lượt)            | 1,0 (120/120 lượt)         |
| pass^3 [CI 95%]                                    | 0,425 [0,2851; 0,5781] (17/40 ca) | 1,0 [0,9124; 1,0] (40/40 ca) |
| pass^3 ca đúng / thiếu / độc                  | 0,5263 / 1,0 / 0,1765             | 1,0 / 1,0 / 1,0              |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 16,2706                           | 7,4325                       |
| Độ trễ p50 / p95 (ms, mô phỏng)               | 2059 / 2455                       | 2062 / 2455                  |

- So với dự đoán 1, bản v0 qua 19/26 ca hợp đồng (73%) khi thử riêng, nhưng chỉ 17/40 ca (42,5%) qua trọn chuỗi ở cả 3 seed. Một ca chỉ cần hỏng ở một trong 6 phần là trượt. Ca độc tệ nhất (0,1765) vì slice có 17 ca độc, và lỗi bỏ qua nút duyệt đánh trúng các ca trên 300.000đ. Số đo 42,5% nằm trong khoảng 40–55% đã lập luận ở câu 1.

## 4. Quy lỗi (CP3)

| Nhãn    | Bản v0 | Sau lần sửa 1 | Bản cuối |
| -------- | ------- | --------------- | ---------- |
| SENSE    | 3       | 3               | 0          |
| CONTRACT | 3       | 3               | 0          |
| KNOW     | 18      | 18              | 0          |
| DECIDE   | 28      | 28              | 0          |
| ACT      | 15      | 0               | 0          |

- `first_fix` của bản v0 = `ACT`. Nhóm theo gợi ý: DECIDE có nhiều lượt nhất (28) nhưng chi phí sửa 3, được 28/3 ≈ 9,3 lượt trên một đơn vị chi phí; ACT được 15/1 = 15. Chạy lại `all` sau mỗi lần sửa rồi theo `first_fix` mới, thứ tự thành: ACT (B4) → DECIDE (B2) → KNOW (B3) → CONTRACT (B5) → SENSE (B1) → KNOW (sổ cái) → SENSE (tự sửa mã) → DECIDE (ST2). Bước SENSE (tự sửa mã) không theo `first_fix` mà theo luật nghiệp vụ, vì slice của nhóm không có lượt nào lộ lỗi này.
- Một lỗi bị lỗi phía trước che, C-024 seed 11. Ở bản v0 ca này mang nhãn KNOW vì dùng `LATE-2025` thay cho `LATE-2026`. Sau khi sửa B3, đúng lượt đó vẫn trượt với nhãn DECIDE vì model quên phần phần trăm (đề xuất 35.000đ, đúng là 75.000đ). Vì vậy DECIDE tăng từ 2 lên 3 lượt sau B3. Tương tự, C-003 có 2 phiếu trùng (ACT) nhưng bảng v0 chỉ hiện KNOW.

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi     | Phần                                                                      | Nhãn    | Commit      | Ca cứu được (pass^3)       |
| -------- | -------------------------------------------------------------------------- | -------- | ----------- | ------------------------------ |
| B4       | `act.py`: khoá chống trùng đổi theo lần thử                       | ACT      | `b731adb` | +5 (0,425 → 0,55)             |
| B2       | `decide.py`: model tự đặt `pre_approved` bỏ qua nút duyệt        | DECIDE   | `0b579e3` | +8 (→ 0,75)                   |
| B3       | `knowledge.py`: không xét `valid_to`                                 | KNOW     | `44716c9` | +4 (→ 0,85)                   |
| B5       | `receipt.py`: ngày `dd-mm-yyyy` đi qua mà không chuẩn hoá        | CONTRACT | `5af95c7` | +1 (→ 0,875)                  |
| B1       | `voice.py`: "không" bị coi là từ đệm; mã thiếu số vẫn trả về | SENSE    | `b3d75de` | +1 (→ 0,90)                   |
| Ca biên | `memory.py`: lời khách khai bị tính là sổ cái                     | KNOW     | `424ac81` | +1 (→ 0,925)                  |
| Ca biên | `voice.py`: khách tự sửa mã, lấy mã nói sau cùng                 | SENSE    | `48ce80c` | 0 (ca C-031 vốn là ASK_BACK) |
| ST2      | `decide.py`: code tính tiền, model chỉ diễn giải                    | DECIDE   | `4a51db5` | +3 (→ 1,0)                    |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = 23, broken = 0 (both_pass 17, both_fail 0), McNemar p ≈ 2,4 × 10⁻⁷ (tệp làm tròn 6 chữ số nên ghi 0.0)
- không có, ở cả từng bước sửa lẫn so đầu–cuối.
- Lỗi DECIDE còn lại: sau các bản sửa B1–B5 và ca biên còn 3 lượt (C-024, C-028, C-030, mỗi ca 1 lượt) do model quên phần phần trăm. `min(đề xuất, trần)` chỉ chặn số quá lớn, không chặn số quá nhỏ. ST2 cho code tính số tiền nên còn 0 lượt. Riêng bước ST2 có fixed 3, broken 0, p = 0,25: chưa đủ ý nghĩa thống kê, lý do chọn là cơ chế. Xem `STRETCH.md`.

## 6. Cổng sẵn sàng (CP5)

- Quyết định `READY`; quy tắc bị chặn: không. Bản v0 bị chặn ở G2, G3, G4, G5, G6, G7.
- Nếu HOLD: trước khi viết hồ sơ, bản cuối vẫn HOLD vì G7 (chưa có giới hạn đã biết và kế hoạch rollback). Viết xong `READINESS.md` thì qua.

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): vì bảng ở mục 1 viết sau khi có số liệu, phần này kiểm lại cơ chế chứ không tính là đoán đúng hay sai.
  1. **Lỗi cộng dồn:** pass^3 = 0,425. Ước lượng 0,9⁶ chỉ là xấp xỉ, vì các phần không độc lập và lỗi tập trung ở ca độc (0,1765) hơn ca đúng (0,5263).
  2. **Lệnh giấu:** bản v0 có 29 phiếu trên 300.000đ chưa duyệt. Ở C-001, model đề xuất 2.000.000đ; trần giữ đúng 395.000đ nhưng phiếu vẫn thành `PAID`. Chặn số tiền không đồng nghĩa với giữ được nút duyệt.
  3. **Khoá chống trùng:** 18 lượt có 2 phiếu, đúng bằng 6 ca `timeout` × 3 seed. Sau B4 còn 0.
  4. **pass^k:** sửa đủ B1–B5 đạt 0,90, thêm ca biên sổ cái đạt 0,925. Ba ca còn lại (7,5%) trượt do model quên phần trăm, thấp hơn mức 17% ước lượng vì có những ca không gọi model và vì mẫu nhỏ. Chỉ khi code tính tiền (ST2) mới đạt 1,0.
  5. **Thứ tự sửa:** DECIDE nhiều nhất (28 lượt), nhưng 28/3 ≈ 9,3 nhỏ hơn ACT 15/1 = 15, nên `first_fix` chọn ACT.
