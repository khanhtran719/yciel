# Metrics, estimands và sample planning

- Spearman: tương quan thứ hạng đơn điệu, average ranks cho ties; không agreement hay causality.
- Kendall tau-b: ưu tiên với ordinal/ties; báo phạm vi cùng brief/cohort, không trộn genre để tạo rank ảo.
- MAE: chỉ khi có target số cùng đơn vị/horizon; nếu log1p outcome phải ghi scale và back-transform bias, không gọi sai số views gốc.
- ICC: báo model/type/definition, single vs average raters, absolute agreement; sensitivity cho 1–5. Consistency không đủ khi một judge luôn chấm cao hơn.
- Krippendorff alpha ordinal: primary reliability với missing/rater counts đúng; low prevalence/ceiling có thể ảnh hưởng. CI cần resample script hoặc channel, không mỗi rating độc lập.
- Bootstrap: paired Δ so baseline; resample highest dependency cluster (channel hoặc script), khoảng 2.000 replicates là kế hoạch compute, không số đã chạy. Với rất ít channel, CI không đáng tin; báo descriptive/INCONCLUSIVE.
- Probabilities: Brier score, log loss, reliability diagram và ECE có bin definitions; ECE nhỏ không đủ khi mẫu ít. Không áp calibration error lên confidence định tính như thể là probability.

Ví dụ **planning assumption**, không power đã mô phỏng: phát hiện corr khoảng 0.30 so 0, alpha hai phía0.05, power0.80 bằng Fisher-z approximation cần n≈[(1.96+0.84)/atanh(0.30)]²+3≈85 độc lập. Nếu m=10 videos/channel và ICC=0.20, design effect=1+9×0.20=2.8; 300 rows tương đương xấp xỉ107 độc lập cho estimand đơn giản. Holdout60 rows chỉ≈21; 300 toàn bộ không đủ đảm bảo validation của complex model. So Δcorrelation, ordinal labels, multiple metrics và cluster shift cần mô phỏng riêng; không dùng công thức này để chứng nhận sample adequacy.

Candidate plan sau pilot: dành sealed holdout có ít nhất≈240 rows nếu các giả định trên giữ, và development/calibration riêng; tổng có thể tới900 hoặc hơn với nhiều channels hơn. Đây là minh họa budget planning, không yêu cầu chắc chắn hoặc ngưỡng đủ universal. 30 channel/300 video market frame không tự cung cấp preproduction scripts, owner outcomes hay quyền calibration.

Chọn một primary metric/experiment trước run; secondary exploratory, báo tất cả outcomes và exclusions. Nếu nhiều hypothesis confirmatory dùng Holm hoặc alpha allocation preregistered. Không optional stopping theo p đẹp; khóa horizon/sample hoặc sequential design từ trước. Statistical significance không thay utility và quyền.
