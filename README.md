<h1 align="center">Day 28 · Capstone C-M3: Ghép các lab rời thành một sản phẩm agent chạy trọn chuỗi</h1>

<p align="center">
  <img alt="Slice 40 ca × 3 seed" src="https://img.shields.io/badge/Slice-40_ca_%C3%97_3_seed-2e548a?style=flat-square">
  <img alt="5 ranh giới × 3 loại ca" src="https://img.shields.io/badge/Contract_test-5_ranh_gi%E1%BB%9Bi_%C3%97_3_lo%E1%BA%A1i_ca-b54708?style=flat-square">
  <img alt="5 lỗi cài sẵn" src="https://img.shields.io/badge/L%E1%BB%97i_c%C3%A0i_s%E1%BA%B5n-B1%E2%80%93B5-8a2e2e?style=flat-square">
  <img alt="Buổi 240 phút" src="https://img.shields.io/badge/Bu%E1%BB%95i-240_ph%C3%BAt-2f8f5b?style=flat-square">
  <img alt="Rubric 100 điểm" src="https://img.shields.io/badge/Rubric-70_m%C3%A1y_%2B_30_coach-667085?style=flat-square">
</p>

<h3 align="center">Từng lab chạy riêng đều qua. Ghép lại thì khách gọi hỏi lô DH-207 và nhận sai tiền.<br><em>Lỗi nằm ở phần nào, sửa gì trước, và khi nào dám nói "sẵn sàng"?</em></h3>

<p align="center"><b>Bài nhóm có phần cá nhân · AI20K K5 · L3–L4 · Track 3 Agent Engineering · Ngày 28 · 3–5 người</b></p>

---

## Bài này làm gì

LogiX-VN (công ty logistics giả lập, đã gặp ở Lab 8) có một **trợ lý bồi thường giao trễ**. Đây là sản phẩm C-M3 ghép từ các ngày của Track 3:

| Phần                    | Ngày      | Việc                                                                                              |
| ------------------------ | ---------- | -------------------------------------------------------------------------------------------------- |
| `product/voice.py`     | N26        | Nghe transcript, chuẩn hoá mã đơn (`"đê hát hai không bảy"` → `DH-207`)             |
| `product/receipt.py`   | N25        | Đọc ảnh phiếu giao (OCR đã tách khối): mã đơn, ngày giao, vùng ảnh làm bằng chứng |
| `product/knowledge.py` | N17        | Tra điều khoản bồi thường **còn hiệu lực ở ngày giao**                            |
| `product/memory.py`    | N18        | Lịch sử bồi thường của chính khách đang gọi, bỏ mục đã vô hiệu                     |
| `product/decide.py`    | N16 + C-M2 | Model tốt nhất từ C-M2 đề xuất số tiền, **code quyết** trần và nút duyệt        |
| `product/act.py`       | N24        | Ghi phiếu qua tool kiểu MCP, khoá chống trùng, chờ người duyệt khi số tiền lớn         |
| `logix/checker.py`     | N19 · N20 | Checker đứng ngoài agent, đọc trạng thái máy chủ phiếu, không đọc lời agent          |

Model ở đây là model giả có seed (`logix/mock_model.py`), đứng thay cho model C-M2 của nhóm. Không cần GPU, API key hay internet trong giờ lab.

Sản phẩm **có 5 lỗi cài sẵn (B1–B5)**, mỗi lỗi ở một phần khác nhau. Không lỗi nào lộ ra khi chạy từng lab riêng với dữ liệu "đẹp". Nhóm tìm chúng bằng contract test và bằng quy lỗi trên các lượt chạy trọn chuỗi, rồi sửa, đo lại có cặp trên **cùng manifest đã đóng băng**, và quyết định cổng sẵn sàng.

Sau buổi này, nhóm làm được:

- Viết hợp đồng cho từng ranh giới giữa các phần (trả gì, kèm bằng chứng gì, khi không chắc thì làm gì) và thử bằng **ca đúng, ca thiếu, ca độc**.
- Chạy trọn chuỗi trên slice cố định, báo pass@1, pass^k, khoảng tin cậy Wilson, chi phí trên mỗi việc làm xong.
- Gắn nhãn mỗi lượt trượt cho **phần hỏng đầu tiên**, chọn chỗ sửa theo số lượng và chi phí sửa.
- So trước/sau có cặp (McNemar) mà không dời cột gôn, rồi ra quyết định `READY / HOLD / ROLLBACK` bằng một cổng có quy tắc.
- Viết hồ sơ sẵn sàng và kịch bản demo năm nhịp cho Demo Day.

Bốn sản phẩm của buổi khớp với slide lab Ngày 28: **(1)** repo chạy bằng một lệnh `python run.py all` · **(2)** bộ contract test 5 ranh giới × 3 loại ca · **(3)** hồ sơ sẵn sàng `READINESS.md` + `results/cp5_readiness.json` · **(4)** kịch bản demo năm nhịp `DEMO_SCRIPT.md` kèm video dự phòng.

## Bắt đầu ở đây

| Bạn muốn làm gì?                   | Mở gì trước?                                                                             | Bạn làm ra gì?                                          |
| -------------------------------------- | -------------------------------------------------------------------------------------------- | ---------------------------------------------------------- |
| Cài máy, tạo repo nhóm             | [SETUP.md](SETUP.md)                                                                          | `python run.py preflight` in toàn ĐẠT                 |
| Hiểu sản phẩm và luật nghiệp vụ | [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), [docs/BUSINESS_RULES.md](docs/BUSINESS_RULES.md) | Biết ca nào phải chi, chờ duyệt, hỏi lại, từ chối |
| Viết contract test (CP1)              | [docs/CONTRACTS.md](docs/CONTRACTS.md)                                                        | `starter/contracts.py`                                   |
| Đo trọn chuỗi (CP2)                 | [docs/METRICS.md](docs/METRICS.md)                                                            | `starter/full_chain.py`                                  |
| Quy lỗi (CP3)                         | [docs/FAILURE_TAXONOMY.md](docs/FAILURE_TAXONOMY.md), [docs/TRACE.md](docs/TRACE.md)           | `starter/attribution.py`                                 |
| Sửa lỗi và so có cặp (CP4)        | [GUIDE.md](GUIDE.md)                                                                          | `product/*.py`, `starter/compare.py`                   |
| Cổng sẵn sàng (CP5)                 | [docs/READINESS_GATE.md](docs/READINESS_GATE.md)                                              | `starter/readiness.py`, `submission/READINESS.md`      |
| Theo dõi mốc giờ                    | [CHECKPOINTS.md](CHECKPOINTS.md)                                                              | Commit đúng mốc                                         |
| Chia vai                               | [TEAM.md](TEAM.md)                                                                            | `TEAM.md`, `TEAM.txt`                                  |
| Biết cách chấm                      | [RUBRIC.md](RUBRIC.md)                                                                        | —                                                         |
| Giữ đúng luật                      | [RULES.md](RULES.md)                                                                          | Không sửa tệp FROZEN                                    |
| Nộp bài                              | [SUBMISSION.md](SUBMISSION.md)                                                                | Tag `nop-d28`, link LMS                                  |

## Bắt đầu nhanh

```bash
python -m pip install -r requirements.txt
echo NHOM07 > TEAM.txt               # thay bằng mã nhóm của bạn (2–24 ký tự A-Z 0-9 - _)
python run.py gen-data               # sinh slice 40 ca riêng của nhóm, đóng băng manifest
python run.py init-report            # tạo submission/REPORT.md, READINESS.md, DEMO_SCRIPT.md và thư mục INDIVIDUAL/
python run.py preflight              # kiểm máy
python run.py contracts              # xem ranh giới nào đang gãy (cần CP1 xong)
python run.py all                    # MỘT LỆNH: chạy cả chuỗi đánh giá, ghi results/
```

Windows: dùng `py -3.12` thay cho `python` nếu cần. Xem [SETUP.md](SETUP.md).

## Lịch 240 phút

```mermaid
gantt
  dateFormat mm
  axisFormat %M′
  CP0 Nhóm, slice, dự đoán      :c0, 00, 15m
  CP1 Contract test            :crit, c1, after c0, 40m
  CP2 Chạy trọn chuỗi, đo      :c2, after c1, 35m
  CP3 Quy lỗi                  :crit, c3, after c2, 35m
  CP4 Sửa B1–B5, so có cặp     :crit, c4, after c3, 45m
  CP5 Cổng và hồ sơ sẵn sàng   :c5, after c4, 25m
  CP6 Diễn tập demo, nộp       :c6, after c5, 45m
```

| Phút    | Chặng                                                     | Lệnh tự kiểm                                                           | Sản phẩm                                                                 |
| -------- | ---------------------------------------------------------- | ------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| 0–15    | CP0 Nhóm, mã nhóm, slice, 5 dự đoán                  | `python run.py check CP0`                                               | `TEAM.md`, `TEAM.txt`, mục 1 của `REPORT.md`                       |
| 15–55   | CP1 Hợp đồng 5 ranh giới × ca đúng / thiếu / độc | `python run.py check CP1`                                               | `starter/contracts.py`, `results/cp1_contracts.json`                   |
| 55–90   | CP2 Chạy trọn chuỗi bản v0, đo pass^k, CI, chi phí   | `python run.py check CP2`                                               | `starter/full_chain.py`, `results/cp2_chain.json`                      |
| 90–125  | CP3 Gắn nhãn lỗi, chọn chỗ sửa đầu tiên           | `python run.py check CP3`                                               | `starter/attribution.py`, `results/cp3_attribution.json`               |
| 125–170 | CP4 Sửa B1–B5 trong `product/`, so có cặp            | `python run.py check CP4`                                               | `product/*.py`, `starter/compare.py`, `results/cp4_compare.json`     |
| 170–195 | CP5 Cổng sẵn sàng, viết hồ sơ                        | `python run.py check CP5`                                               | `starter/readiness.py`, `READINESS.md`, `results/cp5_readiness.json` |
| 195–240 | CP6 Diễn tập demo năm nhịp, nộp                       | `python run.py all && python evaluate.py && python run.py submit-check` | `DEMO_SCRIPT.md`, `INDIVIDUAL/<MSHV>.md`, tag `nop-d28`              |

## Công cụ

| Lệnh                                 | Dùng để                                                                                                                                |
| ------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| `python run.py gen-data`            | Sinh slice 40 ca theo `TEAM.txt` vào `data/my_slice/` và ghi `manifest.sha256`. Đây là "manifest C-M1" của buổi: không sửa |
| `python run.py contracts`           | Chạy 26 ca hợp đồng công khai trên `product/` hiện tại, in mã vi phạm                                                         |
| `python run.py check CP<n>`         | Chạy test công khai của một checkpoint                                                                                                |
| `python run.py all`                 | Contract → trọn chuỗi bản v0 và bản hiện tại (3 seed) → quy lỗi → so có cặp → cổng sẵn sàng                              |
| `python run.py hint CP<n>`          | Gợi ý theo mốc (trích [GUIDE.md](GUIDE.md))                                                                                            |
| `python evaluate.py`                | Điểm máy chấm xem trước trên fixture công khai `P1, P2`                                                                         |
| `python run.py slice --mshv <MSHV>` | Số liệu lát cắt cá nhân của bạn (chọn theo chữ số cuối MSHV)                                                                  |
| `python run.py submit-check`        | Kiểm hồ sơ trước khi nộp                                                                                                            |

## Bản đồ repo

```text
.
├── README.md SETUP.md RULES.md CHECKPOINTS.md GUIDE.md RUBRIC.md SUBMISSION.md TEAM.md
├── REPORT_TEMPLATE.md READINESS_TEMPLATE.md DEMO_SCRIPT_TEMPLATE.md INDIVIDUAL_TEMPLATE.md
├── run.py evaluate.py requirements.txt Makefile FROZEN.sha256
├── logix/        thế giới giả lập: luật, máy chủ phiếu, checker, model giả, harness (FROZEN)
├── baseline/     product_v0: bản sản phẩm đóng băng ở C-M1, dùng làm mốc "trước" (FROZEN)
├── product/      sản phẩm C-M3 — nhóm SỬA ở đây (B1–B5)
├── starter/      5 tệp nhóm VIẾT: contracts, full_chain, attribution, compare, readiness
├── data/         contract_cases.json, fix_cost.json (FROZEN); my_slice/ do gen-data sinh
├── docs/         đặc tả: kiến trúc, luật nghiệp vụ, hợp đồng, chỉ số, nhãn lỗi, trace, cổng
├── tests/        test công khai + fixture P1, P2 (FROZEN)
├── results/      đầu ra của run.py all (commit)
└── submission/   REPORT.md READINESS.md DEMO_SCRIPT.md INDIVIDUAL/<MSHV>.md
```

## Liên kết với các ngày khác

- **Nhận từ C-M1 (Ngày 20):** luật "không dời cột gôn": mọi số đo lại trên manifest đã đóng băng. Ở lab này manifest là `data/my_slice/manifest.sha256`.
- **Nhận từ C-M2 (Ngày 23):** bản model tốt nhất; ở đây là `logix/mock_model.py`. Nó vẫn có lỗi ngẫu nhiên khoảng 6% lượt, nên sau khi sửa B1–B5 pass^k vẫn chưa chắc bằng 100%.
- **Đi tiếp Demo Day:** cùng harness này áp vào sản phẩm thật của nhóm (phần mở rộng ST1, xem [docs/STRETCH.md](docs/STRETCH.md)).

## Góp ý bài lab

Gửi góp ý qua kênh coach thông báo. _(Link biểu mẫu: coach điền trước buổi.)_
