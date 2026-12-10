# Roadmap có gates và quyền quyết định

Lịch là planning sau khi owner quyết triển khai, không lịch đã cam kết hoặc automation đã tạo. Không mở production từ hồ sơ này.

| Stage | Deliverable tối thiểu | Acceptance / stop | Dependencies và owner |
|---|---|---|---|
| R0 — hiện tại | Research dossier+schema+3 script pilot | Đủ traceability; honest blockers | Đã làm; owner đọc quyết đầu tư |
| R1 — pilot A, giả định1–2 tuần | External report wrapper tái dùng S3/S4; schema+policy guard hẹp | EXP-010/012/014,01/05/06 phù hợp; meaningful tests theo engineering contract; no production | Owner cho implementation; engineer không sửa historical |
| R2 — human utility, giả định2–4 tuần sau có panel | Consent+30script/3raters pilot và cost telemetry | EXP-003 đủ precision/time; không thắng checklist→stop hoặc simplify | Người thật, research lead; không tự outreach |
| R3 — market trial, thời gian grant UNKNOWN | Một source/license, packet có provenance;4modes ablation | EXP-004 adds utility/cost; không thêm value→giữ A | Compliance owner xác nhận scope; budget owner chọn provider |
| R4 — owner outcomes, tối thiểu qua horizon28/90ngày | Prospective snapshots+production logs+matched outcomes | Rights/lineage, quality missingness, power plan; không đủ pairs→no predictor | Channel owner cung cấp quyền/data |
| R5 — calibration research | Simple baseline/model; sealed channel/time holdout | EXP-007/008/011; không hơn baseline→NO-GO prediction | Statistician + authorized data; no train/test leakage |
| R6 — reconsider D | Business case với independent evidence | Predictive utility ổn định, cost acceptable, approval+monitoring | Owner quyết mới; không cam kết xây toàn platform |

Điều kiện dừng sớm: critical hallucination, policy bypass, permission không thể có với cost chấp nhận, human baseline tốt ngang hoặc hơn, false positive làm mất nhiều thời gian, confidence không phân biệt error, model edge mất ở holdout. Không bù một gate fail bằng điểm tốt ở gate khác.

Stage không cần thiết cho mục tiêu editorial được bỏ qua: A có thể tồn tại hữu ích mà không bao giờ mở D. Trước implementation mọi behavior change áp dụng risk/test matrix và receipt validator theo engineering agreement; nghiên cứu tĩnh hiện tại chỉ artifact verification, không giả software evidence.
