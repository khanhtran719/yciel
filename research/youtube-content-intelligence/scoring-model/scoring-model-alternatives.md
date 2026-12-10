# Phase 05 — Sáu phương án scoring

Câu hỏi: model nào tạo thêm ích lợi có thể kiểm chứng? Phương pháp: so cơ chế, prerequisites, failure modes và baseline; không fit model khi thiếu dữ liệu/quyền. Evidence: L01/L11–L22; case script đã đọc; [protocols](../experiments/experiment-master-plan.md).

| Model | Giá trị dự kiến | Chi phí/độ khó tương đối | Điều kiện, lỗi chủ yếu | Quyết định |
|---|---|---|---|---|
| A LLM-only | Nhận xét có locator, lập giả thuyết | 1 pass; ít engineering | Variance, verbosity/position bias, hallucination | Baseline cho EXP-001/003/005/006 |
| B Deterministic | Hash, cấu trúc, phép tính, exact repeat | Không model; thấp | Ngưỡng độ dài không phải chất lượng; semantic labels không deterministic | Dùng kiểm hợp đồng; không chấm văn học |
| C Statistical | Cohort, robust regression, ranking | Data lớn hơn chi phí model; trung/cao | Quyền, outcome, leakage, clusters, shift | BLOCKED cho calibration; nghiên cứu ridge/robust trước ML phức tạp |
| D Hybrid | Gate + review + human; market có điều kiện | 1 review + xử lý exceptions | Thêm evidence có thể làm tăng tự tin sai | Khuyến nghị MVP; phải thắng checklist ở EXP-003/004 |
| E Multi-judge | Thấy bất đồng; adjudication theo evidence | 2–4 passes, context tăng | Lỗi tương quan, majority không ground truth | Chỉ dùng rủi ro cao/đánh giá; không mặc định mỗi skill một agent |
| F Historical calibration | Sai lệch theo kênh/time/horizon | Owner dữ liệu và vận hành liên tục | Confounding production/distribution, dữ liệu tương lai, ít channel | Sau permission + EXP-007/008/011/013 |

Normalization/percentile chỉ trong cohort được phép cùng regime, tuổi và format; nêu mẫu số, median/MAD hoặc IQR, không xếp hạng global. Regression cần feature cutoff; shrinkage/Bayesian partial pooling có ích khi ít mỗi kênh nhưng prior không tạo dữ liệu. Learning-to-rank dùng label/preference hợp lệ và held-out groups; time-series so seasonal naive. Các phương pháp này chưa chạy, không có hệ số hay accuracy.

Acceptance: DESIGN_COMPLETE_WITH_LIMITATIONS. Open: effect size, target outcome owner coi trọng, utility và grant. Quyết định: D tối giản trên A+B+human; C/E/F chỉ thử khi có lý do.
