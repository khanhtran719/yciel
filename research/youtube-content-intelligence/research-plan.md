# Kế hoạch nghiên cứu YCIEL

Ngày khóa nghiên cứu: 10/12/2026 (Asia/Ho_Chi_Minh). Phạm vi: nghiên cứu khả thi; không triển khai production, không thu thập dataset video trước compliance gate, không tạo tài khoản/mua dịch vụ/liên hệ người tham gia.

## Kết quả cần giao

Hồ sơ bằng chứng và quyết định GO / CONDITIONAL GO / NO-GO, các tài liệu theo Phase 00–10, thiết kế case study Narrative Lab khi có quyền truy cập, danh sách blocker và kế hoạch thực nghiệm có thể bác bỏ giả thuyết. Tài liệu thiết kế không được trình bày như hệ thống đã triển khai hoặc thí nghiệm đã chạy.

## Giả thuyết trọng yếu

| ID | Giả thuyết | Cách bác bỏ |
|---|---|---|
| H1 | Review có rubric giúp phát hiện lỗi biên tập hữu ích | Không tốt hơn checklist/human baseline; nhiều false positives |
| H2 | Judge ổn định đủ dùng cho triage | Lặp lại hoặc đổi thứ tự gây đổi quyết định đáng kể |
| H3 | Market evidence giúp ra quyết định | Ablation không cải thiện ích lợi hoặc tăng lỗi |
| H4 | Điểm trước sản xuất có khả năng xếp hạng kết quả tương lai | Không thắng baseline trên temporal + channel holdout |
| H5 | Quyền API đủ cho các phép biến đổi dự kiến | Điều khoản cấm hoặc cần phê duyệt chưa có |
| H6 | Có thể tách ảnh hưởng kịch bản khỏi sản xuất/phân phối | Thiết kế quan sát không định danh được tác động riêng |
| H7 | Lợi ích quyết định vượt chi phí | Không tiết kiệm thời gian/giảm lỗi theo ngưỡng chủ dự án xác nhận |

## Phương pháp và nguồn ưu tiên

1. Phase 00: tài liệu khoa học có dataset/phương pháp rõ; phân biệt full text, abstract và metadata; ít nhất 30 nguồn đáng xem xét và ít nhất 10 nghiên cứu sâu nếu nguồn truy cập được.
2. Nguồn nền tảng: tài liệu YouTube/Google chính thức; quota, OAuth, Analytics/Reporting, điều khoản derived metrics 2026. Trang vendor chỉ chứng minh vendor tuyên bố gì, không chứng minh hiệu lực dự báo.
3. Chính sách đọc sớm để ngăn thiết kế sai, nhưng chưa thu thập dữ liệu thị trường thật. Phân biệt quyền đọc, lưu, biến đổi, display, AI inference, training/calibration.
4. Tìm kiếm có ghi truy vấn/URL/thời điểm; dùng phiên bản nguồn truy cập trong phiên. Không tải media, không dùng private endpoints hoặc scraping YouTube.
5. Đánh giá phù hợp tiếng Việt/narrative long-form riêng; nghiên cứu video đã phát hành hoặc có early views không mặc nhiên áp dụng cho script chưa phát hành.
6. Mỗi phase cập nhật registry, decision log và progress. Thực nghiệm thiếu dữ liệu/người/quyền sẽ BLOCKED hoặc PROPOSED, không tạo kết quả giả.

## Acceptance gates

| Phase | Câu hỏi / phương pháp | Gate | Khi chưa đạt |
|---|---|---|---|
| 00 | Khoa học và sự thật nền tảng | Nguồn truy vết được; phân tích sâu ≥10 nghiên cứu phù hợp; giới hạn chuyển miền | Nêu phần chưa xác minh, không tuyên bố predictive validity |
| 01 | Khả năng API và provider | Endpoint/field/auth/quota từ nguồn chính thức; unknown được ghi riêng | Không giả lập quyền/API call |
| 02 | Quyền sử dụng | Ma trận quyền theo hoạt động, phân biệt Mode A/B | Đóng thao tác chưa được phép; tiếp tục thiết kế |
| 03 | Cạnh tranh và sampling | ≥10 giải pháp; dataset design chống thiên lệch | Không thu thập 300 video khi gate chưa đạt |
| 04 | Rubric | Trục riêng, anchors, dẫn chiếu kịch bản, missing-data, hard gates | Không dùng rubric như dự báo |
| 05 | Scoring | So sánh A–F; baseline; confidence không giả xác suất | Không có điểm viral tổng hợp |
| 06 | Skills | Contract, phân loại, dependency, hợp nhất phạm vi | Không viết production SKILL.md |
| 07 | Validation | 14 protocol có giả thuyết, sample rationale, control, gate, trạng thái | Kết quả NOT EXECUTED/BLOCKED được giữ nguyên |
| 08 | Kiến trúc | Quyền trước xử lý; lineage; phiên bản; chi phí và lựa chọn tối giản | Đề xuất, không triển khai |
| 09 | Report | Schema hợp lệ; example phân biệt minh họa/thực nghiệm | Không gán kết quả cho kịch bản thật chưa đọc |
| 10 | Đầu tư | So sánh A–D, điều kiện, ngân sách giả định, stop criteria | CONDITIONAL GO hoặc NO-GO theo scope |
| Case study | Repository + ≥3 scripts + rubric cũ | Xác nhận branch/commit/quyền đọc và so sánh thật | BLOCKED, không thay bằng case study giả |

## Hạn chế vận hành ban đầu

Workspace trống và không phải Git repository tại thời điểm kiểm tra. Không tự khởi tạo Git để tránh biến yêu cầu nghiên cứu thành thay đổi quản lý dự án; không có commit phase. Chưa có API credentials, phê duyệt derived metrics, human panel, dữ liệu owner hoặc repository Narrative Lab được xác nhận. Công cụ web search trả lỗi route_not_found; dùng HTTP đọc nguồn công khai được cấp phép qua công cụ lệnh. Runtime hiện không cung cấp công cụ subagent: các vai trò là góc nhìn tổng hợp của cùng một agent; phần red team là self-review, không phải independent review.

## Cập nhật bàn giao

Phần hạn chế ban đầu ở trên là lịch sử intake. Narrative Lab sau đó đã truy cập và đọc đủ ba script; docs Phase 00–10 hiện có. Trạng thái hiện hành ở research-progress.md, không dùng câu “chưa xác nhận repository” của intake làm blocker hiện tại. No authenticated API/human/outcome grants vẫn còn thiếu.
