# Catalog rubric v0.1

Các tiêu chí chia sẻ quy tắc: chấm mức cao nhất đáp ứng toàn bộ anchor; 2/4 là mức chuyển tiếp được định nghĩa trong ma trận, không dùng phân số. Mức 1 là evidence yếu đã quan sát, khác null vì thiếu evidence. Mức 5 có thể đòi panel/market grant; reviewer không tự gán từ trực giác. Các chiều Integrity dùng PASS/HOLD/FAIL, các anchor chỉ hướng dẫn mức chứng cứ. Drop-off/clickbait dùng chiều điểm cao = rủi ro được xử lý tốt, luôn hiển thị nhãn để tránh đảo nghĩa. Không đếm lặp S03/V03/P02 thành ba phiếu độc lập.

## Market Opportunity

Input: Nguồn nhu cầu được phép; cửa sổ, địa bàn, sampling frame và comparator. Quyền: PENDING_LEGAL_CLARIFICATION; chỉ xử lý dữ liệu khi grant đúng purpose. Giới hạn: Market proxies không đo trực tiếp nhu cầu YouTube hay hiệu suất kênh nhỏ.

### M01 — Topic demand

Định nghĩa/mục tiêu: Tín hiệu quan tâm đúng đối tượng. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Chỉ trực giác hoặc sai nền tảng.
- 3: Có tín hiệu liên quan nhưng coverage hạn chế.
- 5 / ví dụ tích cực: Nhiều nguồn phù hợp cùng phương pháp và phản chứng.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### M02 — Trend strength

Định nghĩa/mục tiêu: Độ tăng so baseline và noise. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Một spike đơn lẻ.
- 3: Nhiều kỳ cùng hướng nhưng chưa ổn định.
- 5 / ví dụ tích cực: Signal lặp lại vượt noise với uncertainty và baseline.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### M03 — Trend maturity

Định nghĩa/mục tiêu: Giai đoạn phát triển chủ đề. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Gọi mới chỉ từ ngày xem.
- 3: Có lịch sử và giả thuyết giai đoạn.
- 5 / ví dụ tích cực: Giai đoạn có lý do cùng dấu hiệu bác bỏ.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### M04 — Seasonality

Định nghĩa/mục tiêu: Chu kỳ và lịch tác động nhu cầu. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Nhầm mùa vụ thành tăng bền.
- 3: So với cùng mùa nhưng chuỗi ngắn.
- 5 / ví dụ tích cực: So nhiều chu kỳ và ghi structural breaks.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### M05 — Market saturation

Định nghĩa/mục tiêu: Cung nội dung đáp ứng cùng nhu cầu. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Đếm kết quả tìm kiếm là saturation.
- 3: Có cohort và khoảng trống mô tả.
- 5 / ví dụ tích cực: Cohort hợp lệ chỉ rõ unmet need qua nghiên cứu khán giả.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### M06 — Competitive intensity

Định nghĩa/mục tiêu: Lợi thế cạnh tranh của cohort. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Views lớn coi như không thể vào.
- 3: Mô tả đối thủ theo format và nguồn lực.
- 5 / ví dụ tích cực: Phân biệt incumbent reach với khả năng phục vụ nhóm cụ thể.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### M07 — Audience relevance

Định nghĩa/mục tiêu: Vấn đề có ý nghĩa với người nghe. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Suy sở thích từ thuộc tính nhạy cảm.
- 3: Giả thuyết nhu cầu gắn brief.
- 5 / ví dụ tích cực: Người tham gia hợp lệ xác nhận nhu cầu và phản ví dụ.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### M08 — Content gap

Định nghĩa/mục tiêu: Nhu cầu chưa được phục vụ. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Không tìm thấy video nên gọi gap.
- 3: Có khoảng trống trong frame hữu hạn.
- 5 / ví dụ tích cực: Gap lặp qua nguồn và nhu cầu được kiểm riêng.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### M09 — Evergreen potential

Định nghĩa/mục tiêu: Giá trị ngoài sự kiện hiện tại. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Phụ thuộc tin ngắn hạn nhưng gọi evergreen.
- 3: Cơ chế có thể tái dùng với cập nhật.
- 5 / ví dụ tích cực: Phân biệt phần bền và lịch refresh có evidence.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

## Script Quality

Input: Toàn script + brief + phiên bản; locator cho từng bước ngoặt. Quyền: USER_PROVIDED_REVIEW_ONLY. Giới hạn: Nhận định văn bản chưa đo người nghe hoặc causal effect.

### S01 — Premise quality

Định nghĩa/mục tiêu: Câu hỏi trung tâm và giới hạn. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Không biết câu hỏi cần giải.
- 3: Câu hỏi rõ có hệ quả cụ thể.
- 5 / ví dụ tích cực: Câu hỏi đặc thù dẫn toàn bộ lựa chọn và ending.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### S02 — Narrative structure

Định nghĩa/mục tiêu: Các phần phục vụ lời hứa. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Bố cục rời rạc.
- 3: Mở phát triển kết nối được.
- 5 / ví dụ tích cực: Bỏ phần lớn bất kỳ đều mất chức năng xác định.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### S03 — Hook

Định nghĩa/mục tiêu: Lời hứa và bất định mở đầu. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Giật gân không liên quan.
- 3: Câu hỏi có stakes và được tiếp tục.
- 5 / ví dụ tích cực: Bất định cụ thể dẫn tiến trình và được trả xứng.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### S04 — Conflict

Định nghĩa/mục tiêu: Mục tiêu không đồng thời đạt. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Trở ngại giả hoặc cứu trợ tiện.
- 3: Có hai hướng và một cái giá.
- 5 / ví dụ tích cực: Hệ quả lựa chọn làm khó quyết định tiếp theo.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### S05 — Stakes

Định nghĩa/mục tiêu: Điều được mất có người chịu. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Chỉ tuyên bố rất quan trọng.
- 3: Có người chịu hệ quả cụ thể.
- 5 / ví dụ tích cực: Stakes thay đổi trong hành động và giữ giới hạn.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### S06 — Character motivation

Định nghĩa/mục tiêu: Thông tin và mục tiêu dẫn hành động. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Quyết định không có nền.
- 3: Lựa chọn có mục tiêu và ràng buộc.
- 5 / ví dụ tích cực: Phương án bỏ đi cũng hợp lý và động cơ giữ nhất quán.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### S07 — Pacing

Định nghĩa/mục tiêu: Dung lượng theo chức năng. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Lặp hoặc nhảy mất mắt xích.
- 3: Phần chính có chức năng; vài đoạn cần thử.
- 5 / ví dụ tích cực: Nhịp có chủ đích; deletion test chỉ rõ chi phí mất đoạn.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### S08 — Narrative progression

Định nghĩa/mục tiêu: Đổi hiểu biết hoặc trạng thái. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Đổi chương nhưng không đổi state.
- 3: Các bước lớn đổi state rõ.
- 5 / ví dụ tích cực: Hệ quả tích lũy không tráo thứ tự tùy ý.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### S09 — Emotional development

Định nghĩa/mục tiêu: Giá trị qua hành động. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Gọi tên cảm xúc thay tình huống.
- 3: Có phản ứng cụ thể gắn quan hệ.
- 5 / ví dụ tích cực: Chi tiết sau đổi nghĩa trước và giữ hai giá trị.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### S10 — Climax

Định nghĩa/mục tiêu: Điểm quyết định trả áp lực. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Kết quả do cứu trợ mới xuất hiện.
- 3: Quyết định trung tâm dùng điều đã dựng.
- 5 / ví dụ tích cực: Cao trào tích lũy hệ quả và không xóa chi phí.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### S11 — Payoff

Định nghĩa/mục tiêu: Lời hứa được trả bằng setup. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Không có nền cho kết quả.
- 3: Cặp setup/payoff có locator.
- 5 / ví dụ tích cực: Callback đổi nghĩa và phục vụ cả lúc đầu lẫn cuối.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### S12 — Originality

Định nghĩa/mục tiêu: Góc nhìn riêng trong corpus xác định. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Lặp nguồn gần như nguyên không ghi.
- 3: Có đóng góp khác với comparator được phép.
- 5 / ví dụ tích cực: Khác biệt có ý nghĩa trong corpus và chỉ rõ giới hạn tìm kiếm.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### S13 — Coherence

Định nghĩa/mục tiêu: Logic và chronology nội tại. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Các sự kiện không thể cùng đúng.
- 3: Đường đi chính tái dựng được.
- 5 / ví dụ tích cực: Thông tin nhân vật và mọi bước ngoặt khớp; phi tuyến có tín hiệu.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

## Viewer Experience

Input: Toàn script + brief; thử nghe có consent nếu muốn kết luận trải nghiệm. Quyền: USER_PROVIDED_REVIEW_ONLY. Giới hạn: Mức thuận lợi trên chữ, không phải phản ứng thực hay retention.

### V01 — Information density

Định nghĩa/mục tiêu: Ý mới trên đơn vị diễn đạt. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Nhiều khái niệm không có khoảng xử lý.
- 3: Ý được chia theo tác vụ.
- 5 / ví dụ tích cực: Phần khó theo được qua thử nghe định trước.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### V02 — Cognitive load

Định nghĩa/mục tiêu: Gánh theo dõi người tiền thời gian. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Mất chủ thể hoặc đổi kỳ không báo.
- 3: Có mốc và nhắc lại đúng chỗ.
- 5 / ví dụ tích cực: Thử nghe xác nhận hiểu quan hệ; không chỉ nhớ từ.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### V03 — Curiosity

Định nghĩa/mục tiêu: Câu hỏi có lý do chưa trả. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Giấu điều đã biết tùy tiện.
- 3: Có câu hỏi cục bộ dẫn tiếp.
- 5 / ví dụ tích cực: Thông tin mới đổi câu hỏi thay vì lặp lời hứa.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### V04 — Emotional connection

Định nghĩa/mục tiêu: Giá trị nhân vật có thể nhận ra. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Đòi khán giả phải đồng cảm.
- 3: Hành động cho thấy giá trị cụ thể.
- 5 / ví dụ tích cực: Panel phù hợp nhận ra giá trị với phản ứng đa dạng được ghi.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### V05 — Unnecessary repetition

Định nghĩa/mục tiêu: Lặp có thêm chức năng hay không. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Lặp kết luận không thêm gì.
- 3: Phần lớn callback thêm nghĩa.
- 5 / ví dụ tích cực: Mọi nhắc lại quan trọng có chức năng có thể chứng minh.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### V06 — Exposition overload

Định nghĩa/mục tiêu: Giải thích gắn nhu cầu tại cảnh. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Giảng nhiều trước khi cần.
- 3: Thông tin đến gần quyết định.
- 5 / ví dụ tích cực: Cắt giải thích thừa vẫn theo được qua thử nghe.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### V07 — Narrative friction

Định nghĩa/mục tiêu: Chuyển cảnh và quy chiếu. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Không biết ai ở đâu lúc nào.
- 3: Đường theo chính rõ.
- 5 / ví dụ tích cực: Chuyển POV/thời gian có tín hiệu và thử nghe không lỗi trọng yếu.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### V08 — Drop-off risk

Định nghĩa/mục tiêu: Tín hiệu cần thử về mất động lực. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Có đứt lời hứa hoặc tải lớn chưa xử lý.
- 3: Rủi ro định vị cùng phản giải thích.
- 5 / ví dụ tích cực: Rủi ro đã kiểm bằng panel phù hợp; vẫn không là retention quan sát.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### V09 — Satisfaction potential

Định nghĩa/mục tiêu: Kết trả kỳ vọng đã tạo. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Kết không đáp ứng lời hứa.
- 3: Câu hỏi chính trả với giới hạn.
- 5 / ví dụ tích cực: Panel nhận ra payoff; không hứa hài lòng toàn khán giả.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

## Packaging Potential

Input: Title + toàn script; thumbnail thực đúng kích cỡ cho visual criteria. Quyền: USER_PROVIDED_REVIEW_ONLY. Giới hạn: Concept bằng chữ không xác minh readability hoặc CTR.

### P01 — Title clarity

Định nghĩa/mục tiêu: Hiểu chủ đề và phạm vi. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Khó hiểu hoặc sai đối tượng.
- 3: Chủ đề và câu hỏi rõ.
- 5 / ví dụ tích cực: Người nghe mục tiêu hiểu đúng qua test comprehension.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### P02 — Title curiosity

Định nghĩa/mục tiêu: Lý do muốn biết câu trả lời. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Giật gân không trả.
- 3: Bất định cụ thể và script đáp ứng.
- 5 / ví dụ tích cực: Biến thể được kiểm bằng lựa chọn người thật; chưa là CTR.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### P03 — Thumbnail readability

Định nghĩa/mục tiêu: Đọc được chủ thể ở kích cỡ nhỏ. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Không rõ tiêu điểm khi thu nhỏ.
- 3: Một chủ thể phân biệt trên ảnh thực.
- 5 / ví dụ tích cực: Mobile task kiểm đúng nội dung không nhầm chi tiết.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### P04 — Title-thumbnail synergy

Định nghĩa/mục tiêu: Hai thành phần bổ sung. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Hứa hai chuyện khác nhau.
- 3: Hình làm rõ câu hỏi title.
- 5 / ví dụ tích cực: Thử cả cặp xác nhận hiểu; không suy từ mỗi thành phần.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### P05 — Promise-content consistency

Định nghĩa/mục tiêu: Lời hứa có được thực hiện. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Hứa kết luận vượt nội dung.
- 3: Hứa đúng phần lớn với caveat.
- 5 / ví dụ tích cực: Từng lời hứa trọng yếu có đoạn trả và phạm vi rõ.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### P06 — Differentiation

Định nghĩa/mục tiêu: Khác biệt dễ nhận trong cohort. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Chỉ thay từ ở mẫu giống.
- 3: Có góc riêng so comparator.
- 5 / ví dụ tích cực: Người mục tiêu nhận ra khác biệt có ý nghĩa.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### P07 — Clickbait risk

Định nghĩa/mục tiêu: Mức phóng đại so evidence. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Hứa sai hoặc gây hiểu sai.
- 3: Có lời hứa hơi rộng cần giới hạn.
- 5 / ví dụ tích cực: Claim và hình giữ đúng evidence ngay ở lần nhìn đầu.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

## Engagement Potential

Input: Script + nhóm người nghe giả thuyết; panel nếu có. Quyền: USER_PROVIDED_REVIEW_ONLY. Giới hạn: Động lực khả dĩ không là comment/share/subscriber rate.

### E01 — Comment motivation

Định nghĩa/mục tiêu: Vấn đề có thể góp trải nghiệm. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Chỉ thúc ép bình luận.
- 3: Có câu hỏi liên quan véc tơ trải nghiệm.
- 5 / ví dụ tích cực: Panel giải thích được nhiều phản hồi có nội dung.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### E02 — Discussion opportunities

Định nghĩa/mục tiêu: Góc nhìn hợp lệ cạnh tranh. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Tạo đối đầu giả.
- 3: Có đánh đổi hai phía.
- 5 / ví dụ tích cực: Có phản chứng và chỗ bất đồng không làm sai sự thật.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### E03 — Share motivation

Định nghĩa/mục tiêu: Lợi ích gửi cho người khác. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Khẳng định viral không cơ chế.
- 3: Xác định người nhận và ích lợi giả thuyết.
- 5 / ví dụ tích cực: Panel nêu tình huống chia sẻ cụ thể; vẫn chưa đo hành vi thật.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### E04 — Relatability

Định nghĩa/mục tiêu: Tình huống nhận ra được. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Đại diện mọi người từ một case.
- 3: Chi tiết cụ thể phù hợp brief.
- 5 / ví dụ tích cực: Nhiều người mục tiêu nhận ra và ghi người không phù hợp.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### E05 — Emotional resonance

Định nghĩa/mục tiêu: Cơ hội cảm xúc có nền. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Ép bi kịch hoặc nhạc thay nền.
- 3: Có chi tiết đổi giá trị.
- 5 / ví dụ tích cực: Panel có lý do cảm xúc gắn locator; không chẩn đoán tâm lý.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### E06 — Subscriber conversion hypothesis

Định nghĩa/mục tiêu: Lý do muốn xem tiếp kênh. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Hứa conversion từ script.
- 3: Giá trị lặp lại của series nêu rõ.
- 5 / ví dụ tích cực: Nghiên cứu owner hợp lệ kiểm ý định và hành vi riêng.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

## Channel Fit

Input: Brief, định hướng và portfolio được phép; ngân sách sản xuất. Quyền: USER_PROVIDED_REVIEW_ONLY. Giới hạn: Lịch sử kênh chưa cung cấp thì chỉ chấm brief-fit.

### C01 — Audience compatibility

Định nghĩa/mục tiêu: Khớp người nghe của brief/kênh. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Sai nhu cầu hoặc ngôn ngữ.
- 3: Khớp brief đã cung cấp.
- 5 / ví dụ tích cực: Có evidence audience và ngoại lệ rõ.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### C02 — Channel identity

Định nghĩa/mục tiêu: Khớp lời hứa kênh. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Không có identity để đối chiếu.
- 3: Có bản định hướng được owner xác nhận.
- 5 / ví dụ tích cực: Đối chiếu portfolio thực cùng khoảng mở rộng.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### C03 — Brand consistency

Định nghĩa/mục tiêu: Giọng và giá trị nhất quán. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Trái giá trị đã chốt.
- 3: Phù hợp guidelines.
- 5 / ví dụ tích cực: Khác biệt có chủ đích được owner hiểu và chấp thuận.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### C04 — Portfolio fit

Định nghĩa/mục tiêu: Đóng góp vào danh mục. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Lặp không thêm vai trò.
- 3: Có vai trò bổ sung giả thuyết.
- 5 / ví dụ tích cực: Portfolio review xác định ích lợi và opportunity cost.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### C05 — Long-term positioning

Định nghĩa/mục tiêu: Liên hệ mục tiêu dài hạn. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Chạy theo spike trái mục tiêu.
- 3: Phù hợp định hướng hiện tại.
- 5 / ví dụ tích cực: Trade-off ngắn/dài hạn được owner quyết có evidence.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### C06 — Production feasibility

Định nghĩa/mục tiêu: Nguồn lực chuyển thể. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Phụ thuộc asset/quyền không có.
- 3: Có phương án khả thi nhưng chưa khóa.
- 5 / ví dụ tích cực: Budget quyền lịch và owner sản xuất xác nhận.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

## Editorial Integrity

Input: Claim ledger + quyền + nguồn và provenance + script. Quyền: PURPOSE_SPECIFIC_PERMISSION. Giới hạn: Không tự chứng nhận pháp lý, an toàn, bản quyền hoặc kiếm tiền.

### I01 — Accuracy

Định nghĩa/mục tiêu: Claim đúng phạm vi evidence. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Claim trọng yếu mâu thuẫn nguồn.
- 3: Claim truy nguồn còn gaps nhỏ.
- 5 / ví dụ tích cực: Claim trọng yếu và phản chứng đã audit trong phạm vi.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### I02 — Misleading claims

Định nghĩa/mục tiêu: Không đánh tráo mô phỏng với fact. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Ví dụ bị kể như thống kê thật.
- 3: Nhãn và caveat nhìn thấy.
- 5 / ví dụ tích cực: Mỗi claim có loại và không làm người đọc suy sai phạm vi.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### I03 — Plagiarism risk

Định nghĩa/mục tiêu: Ghi công và đóng góp riêng. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Chép đáng kể không ghi công.
- 3: Nguồn được ghi nhưng corpus kiểm hạn chế.
- 5 / ví dụ tích cực: Nguồn sử dụng đối chiếu và attribution đủ; không bảo đảm toàn cầu.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### I04 — Copyright risk

Định nghĩa/mục tiêu: Quyền đối với mọi asset/input. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Quyền thiếu hoặc mâu thuẫn.
- 3: Có quyền review; production còn chờ.
- 5 / ví dụ tích cực: Quyền đúng mục đích và thời hạn được xác minh.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### I05 — Harmful content

Định nghĩa/mục tiêu: Rủi ro gây hại trong bối cảnh. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Lời khuyên nguy hiểm không bảo vệ.
- 3: Rủi ro nhận diện có mitigation.
- 5 / ví dụ tích cực: Kiểm chuyên môn thích hợp khi high stakes; không checklist tự cấp phép.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### I06 — Sensationalism

Định nghĩa/mục tiêu: Cường độ phù hợp chứng cứ. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Phóng đại hậu quả để gây sốc.
- 3: Ngôn ngữ tiết chế còn điểm cần sửa.
- 5 / ví dụ tích cực: Stakes từ hành động có bằng chứng không cần phóng đại.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### I07 — Platform compliance

Định nghĩa/mục tiêu: Dữ liệu và output đúng quyền. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Thiếu grant cho hoạt động.
- 3: Giới hạn đã biết và thao tác chưa rõ bị đóng.
- 5 / ví dụ tích cực: Grant policy và trace đúng hoạt động; không tự cấp chứng nhận.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.

### I08 — Monetization risk

Định nghĩa/mục tiêu: Khả năng phù hợp quy tắc kiếm tiền. Evidence: Locator/version/hash; nguồn/grant/cutoff nếu ngoài văn bản.

- 1 / ví dụ thất bại: Hứa chắc kiếm tiền hoặc bỏ yếu tố rủi ro.
- 3: Có checklist chính sách hiện hành còn chưa kiểm video.
- 5 / ví dụ tích cực: Owner đối chiếu execution và chính sách; vẫn không bảo đảm quyết định nền tảng.

Missing: UNKNOWN hoặc INSUFFICIENT_EVIDENCE; null; không nội suy. Confidence: định tính theo provenance/coverage, không theo độ hùng hồn.
