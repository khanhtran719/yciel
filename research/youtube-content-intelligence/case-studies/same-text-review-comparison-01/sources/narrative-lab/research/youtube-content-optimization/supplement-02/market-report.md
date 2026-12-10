# Đối sánh từ danh mục upload — Supplement 02

Ngày snapshot 10/12/2026, Asia/Saigon. **OBSERVED PATTERN:** hai cặp qua bộ lọc tuổi/thời lượng và cùng nhóm chủ đề đã định trước; không xác định nguyên nhân chênh hiệu suất. Mẫu mới cải thiện cách chọn case, không biến quan sát thành thử nghiệm ngẫu nhiên.

## Lấy mẫu trước tính kết quả

Theo [plan](plan.md), lấy đúng trang Videos đầu của ba channel ID có sẵn. [79 tiêu đề](catalog-titles-before-views.json) và [quyết định chọn/loại](selection-before-views.json) khóa trước thu watchpage: Chuyện Lợi 19, Company Man 30, TheOdd1sOut 30. Chọn lần lượt 3 video kinh tế quán ăn/uống và 8 video suy giảm chuỗi nhà hàng. TheOdd1sOut dừng: chỉ có một tiêu đề fast-food review lân cận, không đủ hai chuyện công việc phục vụ/khách hàng. Không lấy trang tiếp, đổi kênh hoặc chuyển sang mọi video hoạt hình.

Đọc đoạn mở mô tả của 11 watchpage xác nhận **lời hứa** phù hợp nhóm; không đổi selection. [Paraphrase và locator](watch-content-before-analysis.json) được [khóa](topic-lock.json) trước tính ratios. Coordinator biết corpus lịch sử; đây không phải blind selection. Raw HTML có chứa views dù file phân loại chỉ lấy title/description; không tuyên bố chưa từng tiếp xúc mọi tín hiệu performance. Không lưu mô tả dài, danh sách patron hoặc transcript trong Git.

## Kết quả đầy đủ, không chọn winner sau tính

Tuổi ngày lịch = ngày snapshot − ngày xuất bản, cả hai đổi về Asia/Saigon từ timestamp có timezone. VPD = public views / tuổi ngày, đơn vị views/ngày lịch tích lũy; không là lượng views mới trong 24 giờ. Giữ quy tắc: cùng kênh/ngày snapshot; tuổi ≥7; chênh tuổi ≤30 ngày; max/min tuổi ≤1,25; max/min thời lượng ≤1,20.

| Cặp | Views công khai | Tuổi ngày | Thời lượng giây | VPD cao/thấp |
|---|---:|---:|---:|---:|
| Phở `E98nMOJu9ww` / Cà phê `UVQLXcCdhdQ` | 359.417 / 125.470 | 33 / 28 | 1.691 / 1.446 | 2,43054 |
| Fazoli’s `mrG4vD37Rqo` / Red Robin `w4q6i-8fvHI` | 384.555 / 321.161 | 70 / 84 | 672 / 681 | 1,43687 |

[11 metadata rows](watch-metadata.csv), [toàn bộ 31 cặp](all-within-channel-pairs.csv), [phép tính](market-calculation.json), [retrieval/SHA](retrieval.json). Có 3 cặp Chuyện Lợi và 28 Company Man; 29 bị loại. Các lý do **không loại trừ nhau**: 29 vượt age ratio, 23 vượt chênh tuổi 30 ngày, 2 chứa video mới một ngày; không cặp nào vượt duration ratio. Không tính performance ratio cho cặp bị loại. Kênh hoạt hình đóng theo stop rule, không được báo có matched group mới.

Cặp phở/cà phê lặp lại SUPPAIR-01 ở snapshot mới, **không phải một replication độc lập hoặc thêm hai video mới vào mẫu 209**. Tỷ số cũ 2,42312 và mới 2,43054 khác do snapshot/tuổi; không lấy chênh lệch này làm hiệu ứng can thiệp. Fazoli’s/Red Robin là cặp khác với 11 cặp lịch sử. Không gộp tất cả cặp thành các quan sát độc lập hoặc cộng dồn counts để làm mẫu lớn hơn.

## Nội dung và giới hạn chuyển giao

**INTERPRETATION từ hồ sơ đã khóa:** CONTENT-02 (0:00–6:10;27:05–28:09) và CONTENT-03 (0:02–1:32;12:00–14:18;21:30–24:01) trong [group 1](../market-research/content-group-1.md) cùng kể kinh tế một quán qua lựa chọn/vốn/lao động và kết quả. Điều này hỗ trợ tính gần nhau hơn chỉ chung nhãn “business”. Đây là tái sử dụng phân tích transcript trước, không lượt nghe/xem mới. Sản phẩm, mùa vụ, kết cục và mức quen thuộc vẫn khác; nội dung gần không chứng minh cùng ý định xem thực tế.

Cặp Company Man có title/description cùng hứa giải thích suy giảm. CONTENT-12 đã có [phân tích](../market-research/content-group-2.md), nhưng không có lượt đọc toàn văn Red Robin trong supplement này. Vì vậy cặp này chỉ **promise/sector-matched**, không nâng thành content-verified pair. Không lấy sự xuất hiện tên một thương hiệu làm chứng cứ tính đúng của lịch sử kinh doanh được kể.

**Counterevidence:** cà phê ít VPD hơn vẫn có lựa chọn, payoff và opportunity cost cụ thể; chưa đủ gọi đó là script kém. Cặp Fazoli’s/Red Robin giữ nhiễu thương hiệu, mức quan tâm, title/thumbnail, phân phối và thành phần audience. Subscriber hiện tại không là subscriber lúc phát hành. Chuyện Lợi có join display 29/07/2026 và 7,49K subscriber ở bổ sung trước: có ví dụ kênh mới theo ngày join với video cao hơn tương đối, không xác nhận một ngưỡng “viral” chung hay lịch sử upload hoàn chỉnh.

**Handoff:** đã làm phép đối sánh khả thi theo Phase02 §2.4; chất lượng suy luận performance vẫn **PARTIAL**. Không yêu cầu causal proof để giao nghiên cứu, nhưng cũng không tuyên bố tìm được công thức thành công. B001/B002/C003, điểm, rubric và khuyến nghị nội dung giữ nguyên.
