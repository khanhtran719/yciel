# Search và provenance

Ngày 10/12/2026. web.run search/open lỗi route_not_found; curl trong sandbox bị DNS, sau khi được cho phép đã đọc các nguồn công khai. Sau đó phiên được chuyển sang network enabled. Không truy cập YouTube video/comments, không gọi API tài khoản.

Truy vấn: “YouTube video popularity prediction Beyond Views Measuring Predicting Engagement Wu Rizoiu Xie”; “Using early view patterns to predict the popularity of youtube videos”; “The tube over time”; “What Makes Online Content Viral”; “The Psychology of Curiosity A Review and Reinterpretation”; “The Role of Transportation in the Persuasiveness of Public Narratives”; “YouTube pre-publication popularity prediction thumbnail title research”. Crossref query kết hợp DOI chính xác và citation chaining. Google HTML không cung cấp kết quả đọc được; Bing RSS không cho kết quả hữu ích và có điều kiện sử dụng hạn chế, không dùng làm dữ liệu thị trường hay evidence.

Loại khỏi registry: arXiv 1709.02504 (graphene) và 1806.01337 (Backdrop), do ID ứng viên không khớp tiêu đề; Crossref tìm The tube over time trả Reproducing Popularity Distribution, được thay bằng DOI chính xác; Loewenstein 2007 là bản in lại, không đếm trùng 1994. Metadata-only được giữ như ứng viên và không gán kết quả chưa đọc. Trang AAAI Beyond Views trả 520: chỉ dùng metadata Crossref nếu cần, không gọi là full-text review.

Tài liệu HTML tải vào vùng tạm chỉ để đọc; hồ sơ giao gồm metadata, hash và ghi chú diễn giải, không bản sao toàn văn bài báo. Hash xác định bytes đã đọc, không chứng minh nội dung đúng. Nguồn động có thể thay đổi; tái lập cần ghi version, retrieval timestamp, truy vấn và license.

## Bổ sung lượt hoàn tất

Đọc3 script đầy đủ với bounded outputs, freeze observations rồi so scorecard v1. Truy xuất docs SQLite, PostgreSQL, DuckDB và JSON Schema; theo HTML redirect DuckDB tới docs2.0 và ghi đúng concurrency scope. Re-fetch bibliography8nguồn ban đầu chưa có retrieval log và fulltext8nguồn để nối provenance; không tính thành nghiên cứu mới hoặc tăng số31. Tool search vẫn không có đường hoạt động đã xác nhận; tiếp tục HTTP primary URLs. Cache raw chỉ ở /private/tmp, không copy toàn văn vào deliverables.
