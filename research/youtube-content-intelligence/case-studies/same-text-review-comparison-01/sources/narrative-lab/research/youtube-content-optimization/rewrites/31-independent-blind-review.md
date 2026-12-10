# 31 — Review toàn văn ẩn điều kiện

**COMPLETE — 3/3 critic toàn văn đã hoàn tất, 297 dòng điểm đã khóa và kiểm.** Final red-team đã hoàn tất sau khóa; [đối soát](../council/final-red-team-disposition.md) tách audit hồ sơ khỏi lượt chấm toàn văn. Đây là condition-hidden review, không double-blind, không thử nghiệm người nghe.

## Thiết kế và thực thi

Mỗi truyện có một writer sở hữu B/C và một critic mới, độc lập với lượt viết, đọc cả ba bản. A giữ nguyên byte của v2. Chỉ một Codex chạy mỗi lần; đã thu exit 0 của session 99476, 59134 và 46962 theo thứ tự. Requested model gpt-6.2-astra/high; actual model/effort UNKNOWN. Không cung cấp mapping, dossiers, forensic, điểm cũ hoặc kết quả experiment cho critic. Brief, nguồn kế thừa, oracle mô phỏng và gói packaging chung giống nhau trong từng bộ. Coordinator biết mapping khi chuẩn bị packet; output được khóa trước phân tích theo A/B/C.

Bộ 01 đọc qua công cụ; bộ 02/03 nhận nguyên văn cùng 13 file được phép trong các khối có số dòng, rồi kiểm hash cục bộ. [Addendum trước lượt chạy](review-input-delivery/README.md) ghi thay đổi cách giao input, không đổi stimulus/tiêu chí. Đây không phải bằng chứng hai cách giao tương đương về nhận thức. Một critic mỗi truyện, cùng họ AI, thứ tự xoay giữa các truyện khác nhau: không có inter-rater agreement Phase10 hoặc loại bỏ ordering bias.

| Bộ | Thứ tự đọc → điều kiện, sau khóa | Raw review / receipt / lock | Preference |
|---|---|---|---|
| 001 | V2510 B → V6138 C → V8702 A | [Review01](review-01/Review.md), [receipt](review-01/Receipt.json), [lock](review-01-lock.json) | B; C có Narrative cao hơn nhưng chậm trả lời promise của gói chung |
| 002 | V9641 C → V4108 A → V7335 B | [Review02](review-02/Review.md), [receipt](review-02/Receipt.json), [lock](review-02-lock.json) | B; mọi rubric/vector hòa A, lợi ích nhỏ ở cách chia L103–107 |
| 003 | V5286 A → V3094 B → V6817 C | [Review03](review-03/Review.md), [receipt](review-03/Receipt.json), [lock](review-03-lock.json) | C; góc nhìn hai phía và payoff lời nhờ, chấp nhận Q thấp hơn A/B |

## Điểm và coverage

| Bộ / bản | Narrative /100 | Integrity /80 | YouTube /80 | C1 Q/C/O/E/P/I |
|---|---:|---:|---:|---|
| 001 A | 80.00 | 62.50 | 75.00 | 4/3/3/3/4/4 |
| 001 B | 82.50 | 67.50 | 75.00 | 4/4/3/4/4/4 |
| 001 C | 92.50 | 72.50 | 71.25 | 3/4/3/4/4/4 |
| 002 A | 86.25 | 75.00 | 75.00 | 4/4/3/4/4/4 |
| 002 B | 86.25 | 75.00 | 75.00 | 4/4/3/4/4/4 |
| 002 C | 93.75 | 72.50 | 71.25 | 3/4/3/4/4/4 |
| 003 A | 91.25 | 72.50 | 67.50 | 4/4/3/4/4/4 |
| 003 B | 91.25 | 72.50 | 67.50 | 4/4/3/4/4/4 |
| 003 C | 97.50 | 75.00 | 71.25 | 3/4/3/4/4/4 |

Narrative đủ 10 chiều. Integrity thiếu Research depth 20; YouTube thiếu Demand 15 và Competition 5: tổng đầy đủ /100 của hai rubric này vẫn NE, không tái phân bổ. C1 đủ 6 chiều, giữ vector, không cộng cùng rubric khác. Raw reviewer có thêm tổng/trung bình C1 mô tả và sensitivity; bảng tổng hợp không dùng chúng để chọn bản. Coverage trong CSV bộ 01/03 là nhị phân, bộ 02 là trọng số; [aggregation](score-aggregation.json) tính coverage từ anchor NE và trọng số đã khóa, không cộng hai cách mã hóa khác nhau.

[Kiểm01](review-01-coordinator-verification.json), [kiểm02](review-02-coordinator-verification.json), [kiểm03](review-03-coordinator-verification.json): mỗi bộ 99 dòng duy nhất, đúng chiều/neo/trọng số/phép tính, 13 input hashes/ranges khớp, output khớp lock. Đây là kiểm cơ học của coordinator, không rater thứ hai hoặc chứng minh nhận thức. Raw receipt dùng các tên trường/range khác nhau đã được đọc theo schema thực; không sửa raw.

## Critical gate, trade-off và lựa chọn

Cả ba critic xét CF-01–08 cho từng phiên bản; không báo material HOLD hoặc confirmed FAIL trong phạm vi chính văn/oracle mô phỏng. Xác thực nguồn ngoài packet, luật và mức đại diện ngành NOT_RUN. Research depth NE không được chuyển thành factual clearance.

Coordinator chấp nhận khuyến nghị **B001 / B002 / C003 để owner review**, theo protocol đã khóa, không thay baseline. [Selection và disposition](selection-and-dispositions.md) giữ locator, các Minor chấp nhận được và phản chứng. Có 15 finding Minor trong ba review, gồm một finding về gói chung. Sáu Minor riêng của các bản được chọn được chấp nhận như trade-off hiện tại, chưa sửa; không tạo revision giả. Finding về mốc “chín năm” được xử lý trong đề xuất bằng cách dùng concept thứ hai đã có, không sửa packet.

Full-script O của A/B002 cùng bằng 3. Không chuyển kết quả O3→4 ở EXP008/010 thành điểm tăng toàn văn. A/B003 cũng hòa ở mọi rubric/vector. C003 được chọn dù Q thấp hơn và tổng C1 mô tả thấp hơn. Các kết quả này chống lại cách chọn winner bằng một tổng duy nhất.

## Lượt lỗi và giới hạn

[Failed attempts](failed-review-attempts.json) giữ bốn lượt không hoàn tất trước review thành công: ba lượt lịch sử, một lượt Sol session97423 exit1 do kết nối bị ngắt sau 54 dòng điểm. [Phần dở](incomplete-full-review-1-resume/ratings.csv) được bảo toàn, không nằm trong 297 dòng tổng hợp, không dùng chọn kết quả hoặc tạo agreement. Các lượt hoàn tất có [execution01](review-01-execution.json), [execution02](review-02-execution.json), [execution03](review-03-execution.json).

Đây là so sánh toàn văn trên chữ, không đo CTR, retention, comprehension, recall hoặc thời lượng audio. C là composite treatment nên không quy nhân quả cho riêng hook/cấu trúc. Điểm giữa Phase04 và Phase10 khác critic/packet, không là measured uplift. Packaging riêng của từng tác giả chưa được thử so với gói chung. Không có publication, production admission hoặc G5.
