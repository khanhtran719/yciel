# Review chính sách và compliance gate

Ngày10/12/2026; đây là rà soát tài liệu nền tảng cho thiết kế, không phải phê duyệt use case từ YouTube. Câu hỏi: được đọc, lưu, biến đổi và đưa cho AI trong điều kiện nào? Đọc Terms, Developer Policies, amendment và revision history; không suy quyền từ API key hoặc purchase dashboard.

## Chính sách2026 thay đổi quyết định

[Revision history](https://developers.google.com/youtube/terms/revision-history) ghi amendment ngày04/05/2026 và cập nhật01/06/2026; chỉ áp dụng cho audited developers có analytics use case đã explicit apply qua form phù hợp. [Derived policy](https://developers.google.com/youtube/terms/derived-metrics-policy) cho ví dụ custom channel ratios/scores, projections, tagging, aggregate sentiment và leaderboards; cần được chấp thuận và phân biệt với số liệu YouTube.

Accepted clients có thể lưu statistical endpoint metrics và derived metrics tới36 calendar months theo amendment. Title, creator name, description và comment text vẫn theo refresh/delete30 days. Không áp dụng36 months cho toàn bộ payload. Approval theo project/use case không phải giấy phép mọi AI pipeline.

## Standard policy không phải một TTL duy nhất

[Developer Policies III.E.4](https://developers.google.com/youtube/terms/developer-policies) có ngoại lệ authorized statistics theo owner consent và recheck authorization/resource mỗi30 days. Other authorized data và non-authorized data thường phải refresh/delete trong30 calendar days; non-authorized statistics không được giữ quá30 days theo standard. Không suy authorized owner history được phép create custom score: storage và transform là hai quyền riêng.

Consent revoke qua app/delete request cần xóa sớm nhất trong7calendar days; revoke qua Google security page có yêu cầu kiểm tra token và xóa trong30 days ở văn bản. Thiết kế chọn internal SLA<=7days cho mọi revoke phát hiện được, không nói đây là cùng một deadline pháp lý. Expired access token có thể refresh khác với revoked grant; fail closed trong lúc chưa xác minh.

## Derived metrics, aggregation và AI

Standard III.E.4.h cấm tạo new/derived metrics từ API Data; owner OAuth không tự miễn. Native documented Analytics report aggregation không đồng nghĩa được xây custom cross-channel opportunity score. Amendment có ví dụ cross-channel ranking, nhưng các phép tổng hợp ngành/trộn dữ liệu và insight về business YouTube vẫn cần đối chiếu scope; không diễn giải thành blanket aggregation license.

Không thấy blanket grant cho training/fine-tuning/calibration trong các trang chính sách đã kiểm tra. NLP sentiment là ví dụ allowed khi accepted analytics use case, nhưng đưa raw comments/owner data cho model provider còn cần consent, purpose, retention, recipient/DPA và license. Inference, training và outcome calibration tách quyền. Unknown => PENDING LEGAL CLARIFICATION và không thực hiện. [Google User Data Policy](https://developers.google.com/terms/api-services-user-data-policy) có transparency, limited-use theo applicable scopes và transfer constraints; phải xác định scope áp dụng, không gán blanket yêu cầu cho mọi public field.

`videoTrainability.get` cho biết rights-holder setting về video training; mặc định off, có thể trễ7days. Không suy nó cấp quyền download/scrape hay áp dụng cho API-derived score dataset. [Guide](https://developers.google.com/youtube/data/video-trainability), [Help](https://support.google.com/youtube/answer/15509945?hl=en).

## Bản quyền, privacy, giới hạn khác

Không scrape/private endpoints/media download/quota sharding; không suy protected attributes từ comments. Script gốc của chủ dự án được review trong scope yêu cầu; quyền third-party quotations/media vẫn cần kiểm tra. Researcher Program có điều kiện academic/publication, không dùng như bypass creator-business constraints. Vendor license phải chứng minh source lineage và downstream AI/commercial rights; nhà cung cấp có score không cấp quyền tự tái tạo score đó.

## Gate và quyết định

- GO research và review text có quyền, không đưa API counters vào score.
- Standard raw API operations: thiết kế khả thi nhưng credential và operational consent chưa có => NOT EXECUTED.
- Derived market dataset300 videos, historical ranking và AI calibration: BLOCKED_PENDING_APPROVAL.
- Training hoặc ambiguous cross-source reuse: PENDING LEGAL CLARIFICATION.

Open questions: amendment grant cụ thể bao phủ tagging/retrieval embeddings/calibration tới đâu; approved recipient/model terms; scope minimum Analytics; internal use vs external redistribution. Chủ dự án quyết định xin quyền ở giai đoạn sau; không gửi form trong nghiên cứu này.
