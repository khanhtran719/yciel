# Sampling và leakage controls

| Rủi ro | Thiết kế kiểm soát | Giới hạn còn lại |
|---|---|---|
| Survivorship/deleted videos | Lưu frame/exclusion/censored status; không xóa case mất nguồn khỏi denominator | Không quan sát video đã biến mất trước khi frame được tạo |
| Search-result bias | Channel uploads làm frame chính; search nhiều query chỉ discovery; log rank/query/time | Frame vẫn không là census toànYouTube |
| Channel size | Stratified channels; cap/video per channel; cluster bootstrap | Sub counts làm tròn; không thay size bằng demand |
| Age/time | Outcome tại cùng upload-age; rolling temporal split; regime2025/2026 riêng | Late evergreen growth và calendar shocks |
| Language | Tiếng Việt primary; human language review; không dùng geo thay language | Ít niche/ít audience trong cohort |
| Success selection | Random eligible videos trước outcome; stratified tail subset ghi weight | Tập quyền owner có thể tự chọn |
| Leakage | Feature availability timestamp<=cutoff; split trước normalization; holdout theo channel/topic | Foundation model có thể đã thấy published scripts; prospective tốt hơn retrospective |
| Measurement shift | Version metric definitions; không nối rawviews qua regime như cùng outcome | Không nhất thiết có bridge để convert historical counts |

Phương pháp: kế hoạch chưa thực thi. Căn cứ L01, L21, L23 và [Data revision](https://developers.google.com/youtube/data/revision_history). Không dùng outcome grouping để chọn predictor/features rồi gọi holdout. Khóa model selection trên validation; test mở một lần, retry là study version mới. Negative-control feature (ngẫu nhiên/time-shuffled) và feature-audit trước đánh giá.

Acceptance: DESIGN_ONLY; chưa có sample thực, không có representativeness estimate. Không dùng300 để tự chứng nhận power.
