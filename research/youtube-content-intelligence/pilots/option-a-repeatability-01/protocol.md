# YCIEL-A-R01 — pilot lặp lại nhận xét văn bản

Ngày giao thức: 10/12/2026, Asia/Ho_Chi_Minh. Khóa trước lượt gọi model đầu tiên bằng `protocol-lock.json`.

## Câu hỏi và phạm vi

Cùng một toàn văn, brief, packaging và rubric Narrative Quality v0.1 frozen, các phiên AI mới có giữ ổn định mức neo, nhận xét có locator và đề nghị biên tập không? Đây là convenience sample ba kịch bản khác thể loại, mỗi bản năm lượt (15 lượt dự kiến), không phải EXP-001 30-script, human EXP-003, kiểm định nhân quả hoặc bằng chứng dự báo YouTube. Không xếp hạng ba thể loại. Không sửa Narrative Lab, không thu dữ liệu YouTube.

Đầu vào sao chép nguyên byte từ human packet; chỉ bản rubric tự chứa đã được packet thay liên kết lịch sử bằng chữ. Không đưa scorecard cũ, development notes, nhận xét coordinator hoặc kết quả lượt khác cho evaluator. Prompt được sinh một lần cho mỗi script và dùng nguyên byte ở năm lượt; số lượt chỉ nằm ngoài prompt. Trong prompt, số dòng gốc được thêm ở bên trái toàn văn để đối chiếu. Đánh giá bằng tiếng Việt; toàn văn phải được đọc. Đây là fresh-context AI review, không phải người chấm độc lập hoặc double-blind. Không xác minh được pretraining contamination hay ngữ cảnh ẩn của dịch vụ.

## Cấu hình và giới hạn

Vai trò `ai_engineer` được sao chép cùng chỉ dẫn đầy đủ; cấu hình yêu cầu `gpt-6.1-sol` / `high`. Codex CLI hiện có, `exec --ephemeral --ignore-user-config --skip-git-repo-check --json`, sandbox read-only, working directory tạm trống, toàn bộ đầu vào inline. Không dùng bypass/ignore-rules, không cài dependency hoặc đổi model khi không hỗ trợ. Bỏ user config để giảm tích hợp không liên quan; đây không phải chứng minh sandbox. Tắt các feature shell/apps/browser/computer-use đã thấy trong local feature list và web search trong config; evaluator được yêu cầu không dùng tools. Lưu argv và JSONL; nếu thấy tool event, dừng, không coi lượt đó hợp lệ. Việc giám sát sự kiện là phát hiện sau sự kiện, không bảo đảm ngăn mọi tool side effect; sandbox read-only và không cấu hình connector là giới hạn chính của phạm vi thực thi.

Chạy một lượt đầu (001/r1); chỉ mở tiếp sau khi đọc receipt, JSONL, output và usage. Tối đa ba tiến trình đồng thời sau pilot đầu; tiến trình điều phối không tự retry. Mỗi lượt tối đa 300 giây, output files tổng tối đa 2 MB (kiểm theo polling); mỗi lượt đã hoàn tất tối đa 80.000 input và 12.000 output tokens theo usage CLI. Đây là ngưỡng dừng các lượt tiếp, không hard cap token phía provider; usage thường chỉ xuất hiện cuối lượt. Dự kiến tối đa 15 lần gọi, không quá 1.200.000 input /180.000 output tokens theo các ngưỡng, có thể vượt tối đa phần đang chạy nếu chạy song song. Không có dollar-spend cap đã xác minh. Không mua thêm gói/dịch vụ. Dừng khi model không sẵn sàng, lỗi transport/config, timeout, tool event, usage thiếu/vượt ngưỡng hoặc integrity đầu vào sai. Một output sai cấu trúc/locator giữ nguyên là invalid; dừng để phân loại thay vì tự sửa/resample. Mọi thay đổi giao thức sau lần đầu phải có amendment và cohort mới; không gộp ngầm.

## Output và kiểm tra

- N01–N10 đúng một lần, anchor thuộc 0/25/50/75/100 hoặc null (`NE`), confidence low/medium/high, rationale, counterevidence và locator kèm trích nguyên văn. Không có điểm tổng do model tự cộng; analyzer dùng weights 10,10,15,10,15,10,10,10,5,5. Chỉ có tổng /100 khi đủ 10 chiều. NE không thành 0, không tái chuẩn hóa. Giữ raw output.
- Locator: 1-based start/end của script gốc; trích dẫn phải có nguyên văn liên tục trong đoạn đó. Kiểm máy chỉ xác minh locator/trích dẫn, không xác minh suy luận có đúng hay anchor có hợp lý. N09 khi đánh giá setup/payoff cần cả hai vị trí; N07 khi lập luận đổi nghĩa cũng cần cặp evidence phù hợp. Coordinator đọc chất lượng ngữ nghĩa riêng, không đổi raw anchor.
- Điểm mạnh và vấn đề thật có evidence; không tạo đủ số lượng cho đẹp. Issue có dimension, mức độ, lời giải thích, sửa đề xuất và cách kiểm. Editorial disposition: NO_TEXT_CHANGE_IDENTIFIED / REVISE_AND_REVIEW / INSUFFICIENT_TEXT_EVIDENCE; không tương đương READY_FOR_PRODUCTION. Integrity/production: NOT_ASSESSED; market/CTR/retention: NE.
- Một lượt chỉ vào phân tích khi exit0, có đúng một turn.completed và usage, không tool event, full_read=true, đúng script, đủ contract/schema và locator hợp lệ. Lượt lỗi/timeout/invalid không được điền bù. Tính mẫu số thực tế riêng từng script; thiếu lượt báo incomplete. Không tự đổi điểm vì thiếu đồng thuận.

## Phân tích định trước

Mỗi chiều: phân bố anchor và NE, min/max, median anchor có điều kiện trên các giá trị quan sát; không suy reliability population từ ba script. Mỗi script: tổng từng lượt nếu đủ chiều, median và range tổng, số lượt theo editorial disposition. Chỉ báo biến thiên mô tả, không p-value/ICC/kappa hoặc khẳng định có giá trị thực tế từ agreement. Báo locator pass/fail trước loại trừ cùng mẫu số.

Issue agreement chỉ đối chiếu thủ công sau khóa raw output: nhóm theo cùng vấn đề + đoạn + cơ chế, giữ dissent và counterexample; không dùng lexical similarity như agreement. Nếu không làm semantic coding đầy đủ, báo NOT_RUN, không suy từ số lượng issue. Thời gian wall-clock và usage input/cached/output từ CLI; không suy dollar cost/tiết kiệm người thật khi chưa đo. Requested model/effort tách khỏi actual served model/effort; nếu event không cho biết thì UNKNOWN.

Người thật: chuẩn bị phiếu tiếp nhận và so sánh usefulness nhưng không liên hệ, tạo người chấm hay điền điểm. Chấm cá nhân trên cùng input trước khi xem AI; baseline S3/S4 cùng version phải có review mới và đo thời gian. Reviewer v1 lịch sử không phải baseline tương đương v2. Phase13 listener comprehension là nghiên cứu khác; không nhập làm editorial rating. Giá trị biên tập, inter-human agreement và predictive validity vẫn NOT_RUN khi chưa có dữ liệu.

## Tiêu chí hoàn tất

Giao kết quả thực nhận (kể cả BLOCKED/INCOMPLETE), raw attempts/config/hash, thống kê đúng mẫu số, kiểm harness theo evidence contract, phiếu human còn trống và bước tiếp theo. Không nâng 14 thí nghiệm gốc từ 0 run; pilot có registry riêng. Không phải S3/G3 acceptance hoặc production approval.
