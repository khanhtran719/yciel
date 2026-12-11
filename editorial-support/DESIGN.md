# Lớp hỗ trợ biên tập tối thiểu — quyết định triển khai

Phạm vi được chủ sở hữu ủy quyền ngày 11/12/2026: triển khai tại YCIEL, tái dùng S3/S4, giữ workflow hiện có; giao sản phẩm đã kiểm tra để duyệt cuối. Đây là phần triển khai mới sau nghiên cứu, không sửa kết quả nghiên cứu cũ.

Chọn Python 3.9+ standard library và ba thao tác: `prepare`, `collect`, `report`. `check` kiểm tra lại tính toàn vẹn một gói. Không cần cài dependency, dịch vụ, database hay dispatcher. Chỉ thao tác thư mục `runs/` cạnh chương trình; ID không phải đường dẫn. Narrative Lab được đọc một lần để chụp S3/S4 và các hợp đồng/tiêu chuẩn liên quan; không gọi foundation, Git, model hoặc mạng. Giữ workflow mười bước/năm gate và quyền ghi của thread Narrative Lab hiện tại.

Giữ file thủ công hoàn toàn sẽ tiếp tục có nguy cơ gửi nhầm bản/trích dẫn. Dùng trực tiếp foundation sẽ đụng state do thread khác sở hữu. Wrapper file độc lập xử lý đúng phần thiếu với chi phí nhỏ hơn; gỡ bỏ bằng cách ngừng sử dụng wrapper, không cần migrate/rollback Narrative Lab.

Hợp đồng nhỏ riêng `yciel.* /1` kế thừa quy tắc snapshot, locator, missing-data và finding của tài liệu nghiên cứu và S3/S4. Đây **không** phải triển khai toàn bộ `evaluation-result.schema.json`, không phải payload foundation. Không thêm tổng điểm hay trường READY_FOR_PRODUCTION. Canonical S3/S4 được chụp nguyên byte và giữ đường dẫn tương đối; đây là snapshot để replay, không phải fork tiêu chuẩn. Coordinator tiếp tục giao review và kiểm authenticity trong workflow hiện có.

## Invariants và tiêu chí nghiệm thu

|ID|Điều phải giữ|Kiểm tra cần có|
|---|---|---|
|I1|Script/brief/nguồn/contract đóng băng theo bytes; review bind toàn packet; bản khác không dùng lẫn|Chuỗi prepare→collect→report, đổi brief/script, tamper packet|
|I2|Locator/hash/quote đúng; khai full read phải phủ toàn script; không biến thiếu oracle thành PASS|Quote sai hoa/thường, dòng ngoài biên, đọc thiếu, PASS không oracle, HOLD/NOT_RUN|
|I3|Raw review, normalized report và receipt riêng; không giả reviewer/approval|Sai identity/hash receipt, fixture ở live, author tự nhận độc lập; report không cấp G3–G5|
|I4|Một đường dẫn chỉ được tạo mới; lỗi/đồng thời không ghi đè; chỉ ghi trong runs|Hai process cùng ID, symlink/path traversal, output dở dang, giữ nguyên inputs|
|I5|Synthesis giữ ưu tiên material, điểm tốt không lấp gap; thiếu/invalid review nổi rõ|Material HOLD/Critical, thiếu S4, report JSON và Markdown|
|I6|Không sửa lịch sử, approved scripts hoặc Narrative Lab; dùng lại S3/S4 đúng scope|So 311 hash nghiên cứu trước/sau, snapshot source đúng byte, không có side effect ngoài runs|

Risk **MEDIUM**: công cụ cục bộ, có thể ngừng dùng, không thay bản gốc hoặc state bên nhận; rủi ro chính là report gán sai phiên bản hoặc tạo cảm giác đã kiểm chứng. Các boundary thật là filesystem và subprocess CLI. Các kiểm concurrency/recovery được làm bổ sung vì output append-only dù không có shared mutable database.

Test được viết trước implementation. Không có CLI cũ để tái hiện bug: baseline RED của hành vi cũ không áp dụng; không tạo stub lỗi để làm bằng chứng RED giả. Oracle là hợp đồng S3/S4 và ví dụ nhỏ khai rõ expected bytes/range/status, không dùng implementation tính expected.

## Giới hạn chủ ý

- Hash/line-range chứng minh liên kết cơ học, không chứng minh người thật đã đọc, đánh giá đúng hay độc lập. Receipt là khai báo có binding; coordinator kiểm nguồn thực thi.
- Snapshot cố định không tự biết một final mới xuất hiện bên ngoài. Đổi script/brief/nguồn thì tạo packet mới. Không tự áp review cũ cho final mới.
- `COMPLETE` là hoàn thành phần review, không phải findings đã giải quyết. Material finding luôn giữ cảnh báo trong report; không có lệnh tự resolve. Revision và gate reconciliation thuộc workflow hiện có.
- Symlink và ID traversal bị chặn cho lỗi vận hành; không là sandbox chống người có quyền sửa chương trình/manifest. Output dở dang được giữ, không tự retry/xóa; kiểm tra rồi dùng ID mới. Không cam kết giao dịch chống mất điện toàn filesystem.
- Không thu market/audience, không dự đoán CTR/retention, không chứng minh hiệu quả kinh doanh hay chất lượng của model. Demo tổng hợp là fixture, không đánh giá lại ba bản đã duyệt.
