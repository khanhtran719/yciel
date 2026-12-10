# Kết quả YCIEL-A-R01 — 10/12/2026

**Addendum — không thay kết quả cohort:** đã tìm được [review S3/S4 lịch sử cùng ba hash v2](../../case-studies/same-text-review-comparison-01/README.md). Do đó phát biểu dưới đây rằng chỉ có reviewer v1/chưa có review cùng hash không còn đầy đủ; cần phân biệt comparator cùng văn bản đã đối soát với matched-workflow experiment vẫn NOT_RUN. [OWNER_ONLY_REVIEW](../../case-studies/same-text-review-comparison-01/owner-handoff.md) thay yêu cầu tuyển người/audio/review mới cho bước hiện hành. Giữ nguyên STOPPED_INCOMPLETE, raw scores, invalid và các giới hạn của lần chạy.


**STOPPED_INCOMPLETE: 8/15 lượt đã chạy, 7 hợp lệ, 1 invalid; 7 lượt chưa mở.** Phần chạy và phân tích cohort đã dừng có receipt đầy đủ; mục tiêu năm lượt hợp lệ mỗi script chưa đạt. Không coi đây là hoàn thành EXP-001 30-script hoặc human EXP-003.

Khuyến nghị giữ **CONDITIONAL GO cho hỗ trợ biên tập có người xem lại**; chưa có bằng chứng để tích hợp scoring tự động, khẳng định vượt workflow hiện tại hoặc dự báo hiệu suất. Không sửa script, skills, production hoặc dữ liệu lịch sử Narrative Lab.

## Vì sao dừng

002/r2 trích đúng L112 nhưng đổi chữ đầu câu từ `Anh kẻ…` thành `anh kẻ…`. Đây là lỗi viết hoa, không phải bịa tình tiết hoặc dẫn sai đoạn. Giao thức yêu cầu quote nguyên văn nên cả lượt bị loại khỏi phân tích chính và dừng mở thêm lượt. Tại khi phát hiện, 003/r2 và001/r4 đã chạy; chúng kết thúc trong giới hạn ban đầu. Không sửa raw, không chấm lại, không thay model, không chạy bù. Xem [stop record](evidence/stop-decision.json), [chẩn đoán lỗi](evidence/invalid-output-diagnostic.json) và [giải thích](evidence/stopping-interpretation.md).

Bài học về thiết kế: cohort tương lai nên phân biệt khớp nguyên văn, khác hình thức và dẫn chứng không được hỗ trợ; không nới quy tắc hồi tố cho dữ liệu hiện tại. Dừng sớm theo output khiến mẫu còn lại không cân bằng và không phải cơ sở ước lượng tỷ lệ lỗi tổng quát.

## Thống kê mô tả — chỉ lượt hợp lệ

|Script|Dự kiến|Đã chạy|Hợp lệ|Tổng Narrative từng lượt hợp lệ /100|Median|Khoảng|
|---|---:|---:|---:|---|---:|---|
|001 — Kiện hàng có hai địa chỉ|5|4|4|83,75;86,25;86,25;88,75|86,25|83,75–88,75|
|002 — Hẹn trả vào thứ Sáu|5|2|1|91,25|91,25|Không đánh giá biến thiên với n=1|
|003 — Chừa chỗ cho một cái tên|5|2|2|97,50;97,50|97,50|97,50–97,50, chỉ hai lần gọi|

Đây là điểm theo rubric narrative do lab đề xuất, **không phải xác suất thành công, chất lượng đã kiểm định hoặc bảng xếp hạng giữa thể loại**. Analyzer cộng weights từ anchor; không có NE trong10 chiều của bảy lượt hợp lệ. Market/CTR/retention giữ NE; integrity và production NOT_ASSESSED. Các mẫu số khác nhau không được điền bù.

001 thay đổi N07 (50 ở r1;75 ở r2–r4) và N08 (75 ở r1–r3;100 ở r4). Tám chiều còn lại giữ nguyên trong bốn lượt này. 002 không đủ lặp hợp lệ. 003 trùng cả10 anchor qua hai lượt, chín chiều ở100; cần kiểm nguy cơ dồn điểm cao trước khi dùng score cho quyết định. Sự đồng thuận của AI không xác minh anchor đúng.

Cả bảy lượt hợp lệ chọn `REVISE_AND_REVIEW` trên chữ. Không coi đây là S3/G3 acceptance, đủ điều kiện sản xuất hay sự đồng thuận của người thật. [analysis.json](analysis.json) lưu đủ phân bố theo chiều; [registry](attempt-registry.csv) giữ cả lượt invalid. Machine field `semantic_issue_agreement=NOT_RUN`: chưa có coding/adjudication độc lập đầy đủ; đọc đối chiếu định tính nằm riêng bên dưới.

## Điều hữu ích đã thấy và phần chưa biết

[Đọc đối chiếu chi tiết](editorial-observations.md) giữ cả đề nghị và phản chứng. Trong cả bốn lượt001, nhánh môi trường L85–87 được nêu như điểm ngắt mạch; nhưng nhánh này cũng trả lời trường hợp hàng không bán lại được, nên chưa thể tự động cắt. Các lượt không luôn chọn cùng vấn đề ngôn ngữ dù cùng anchor. 002/r1 nêu tải khái niệm ở đoạn quyết toán; đây là giả thuyết cần người đọc/nghe kiểm. Hai lượt003 cùng nêu câu nén chủ thể tại L113, một sửa cụ thể để người biên tập cân nhắc.

Đã quan sát được output có locator, lời khuyên và cách kiểm; **chưa đo được usefulness, tiết kiệm thời gian hoặc lợi thế so với S3/S4**. Reviewer lịch sử chấm v1 nên không làm baseline định lượng cho v2. Chưa có bản sửa được người thật đánh giá, review S3/S4 mới trên cùng hash, human panel hoặc dữ liệu sau phát hành. Thử nghe Phase13 là nghiên cứu khác.

## Runtime và tài nguyên đã quan sát

Tám phiên Codex CLI ephemeral nhận ba prompt đóng băng (cùng prompt nguyên byte trong các lần lặp mỗi script), chỉ dẫn `ai_engineer` inline, model yêu cầu `gpt-6.1-sol`, effort `high`. Không có subagent/custom-role invocation được runtime chứng minh. CLI quan sát trước khi chạy là 0.167.0; interpreter cố định `/usr/bin/python3` 3.9.6. Actual served model và actual effort: **UNKNOWN**, vì JSONL không cung cấp. Task prompt cố định không bảo đảm toàn bộ system context hoặc sampling phía dịch vụ giống nhau; không kiểm soát seed/temperature.

Tất cả tám subprocess exit0, có một turn.completed với usage; không ghi nhận tool events. Bảy output qua contract; một output bị loại như trên. Wall time mỗi lượt129,610–202,524 giây, median145,664 giây. Tổng thời gian cộng từng tiến trình1.215,925 giây, **không phải thời gian chờ thực** vì có tối đa ba tiến trình song song.

Usage CLI cộng cả lượt invalid: **288.372 input tokens**, trong đó **20.608 cached input tokens** được báo riêng; **55.344 output tokens**, trong đó metadata báo23.312 reasoning output tokens. Không cộng các trường con lần nữa. Các con số là telemetry của CLI, không hóa đơn; dollar cost và chi phí cơ hội quota ChatGPT chưa xác minh. Mỗi lượt dưới ngưỡng tiếp tục80.000 input/12.000 output và giới hạn300 giây; không có hard monetary cap đã chứng minh. Không mua dịch vụ hoặc cài dependency.

## Kiểm tra và giới hạn bằng chứng

- **PASS — harness:**7 contract/unit tests và3 local subprocess integration tests. Oracle gồm75 toàn thang,71,25 khi N03=50,NE giữ coverage85/total null, malformed/duplicate JSON, thiếu/lặp dimension, quote sai, nonzero exit, không ghi đè, timeout, tool event và output limit. [Engineering record](evidence/engineering-record.json) có scope hash/command/exit/receipts; executable evidence validator đã PASS. Đây là kiểm harness, không kiểm định model semantics hay toàn bộ JSON Schema chuẩn.
- **PASS trong phạm vi — provenance:** protocol/input/prompt khóa trước lượt đầu; raw attempt hashes và source script hashes được kiểm lại. [Result integrity](evidence/result-integrity.json) ghi 345 evidence references: 344 khớp quote/range chính xác, 1 khác viết hoa. Số này tính cả lượt bị loại; không phải 345 nhận định độc lập. Trích dẫn khớp máy không tự chứng minh nhận định hoặc điểm đúng.
- **Self-review:** coordinator đọc toàn văn ba bản, output đầu và issues của các lượt; có đối chiếu định tính, không có độc lập code review hoặc semantic audit toàn bộ lý do gán điểm. Không báo inter-rater reliability hoặc hypothesis test.
- **NOT_RUN:** human editorial ratings, matched-baseline comparison, listener outcomes trong pilot này, cross-model, market validation và predictive validity. Whole Narrative Lab unchanged vẫn INCONCLUSIVE do công việc đồng thời; riêng source hashes đã khớp và task này không ghi vào repo đó.

## Bàn giao bước tiếp

[Gói human review](human-review/START-HERE.md) đã chuẩn bị, phiếu còn trống. Chủ dự án chọn reviewer, cách lưu/giữ dữ liệu và xác nhận đồng ý tham gia; reviewer chấm độc lập trước khi xem AI. Chỉ khi có baseline mới cùng version và phản hồi usefulness mới quyết định có cần thêm lớp YCIEL vào S3/S4. Không có outreach, đăng bài, video, API/account collection hoặc production changes được thực hiện.
