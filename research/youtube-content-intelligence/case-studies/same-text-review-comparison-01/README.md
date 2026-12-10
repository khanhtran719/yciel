# Đối chiếu cùng văn bản: YCIEL và review S3/S4 đã có

Ngày 10/12/2026, Asia/Ho_Chi_Minh. **DESCRIPTIVE_COMPARISON_COMPLETE_WITH_LIMITATIONS.** Đã xác nhận ba bản A trong review toàn văn của Narrative Lab trùng byte với ba script v2 đóng băng của pilot YCIEL. Có thể dùng lại review đó để đối chiếu; không cần gọi thêm AI chỉ để có nhận xét trên cùng văn bản. Chưa có bằng chứng YCIEL tốt hơn hoặc đem lại lợi ích ròng so với S3/S4. Khuyến nghị vẫn là **CONDITIONAL GO cho hỗ trợ biên tập giới hạn; NO-GO cho nền tảng dự báo đầy đủ**.

Đọc [bản bàn giao owner](owner-handoff.md) để quyết định kịch bản 002. Gói này chỉ đối soát tài liệu đã tồn tại, không phải một review độc lập mới, thử nghiệm mới, sửa script hoặc nghiệm thu sản xuất. Không có lượt gọi reviewer mới. Pilot gốc vẫn **STOPPED_INCOMPLETE: 8 lượt mở, 7 hợp lệ, 1 invalid, 7 chưa mở**.

## Bằng chứng được dùng lại

[Manifest](source-manifest.json) lưu 76 bản sao nguyên byte từ Narrative Lab, cùng đường dẫn gốc, hash và thời điểm chụp. HEAD lúc chụp là `f0cc40e367c6d2c67022fd4525698742c4662746`; đây là HEAD khi thu bằng chứng, không phải commit thực thi review. Các review có lock/receipt riêng. Liên kết tương đối nằm trong bản sao nguồn vẫn theo repository gốc; dùng manifest hoặc các liên kết được chọn trong báo cáo này để tra cứu.

| YCIEL / phiên bản lịch sử | SHA-256 script v2 và bản A đã review | Dòng toàn văn ghi trong receipt |
|---|---|---:|
|001 / V8702|`c5f8b26466d119b7c696bf8a75be25bd22209a6438407df2ed2edac2c0ee1f51`|101|
|002 / V4108|`6d02ea15e096a433fae1fb6edacb21851f41b802efc6a4ac0766ffaf8f75c4ea`|116|
|003 / V5286|`6b8a36ba0c444edad18baf4f8672922652b0fe82f3e5ff5db46fbc432fe41126`|145|

Đã đối chiếu 15 output với ba lock, 39 input records với hash trong receipt, mapping A và toàn bộ khoảng dòng được ghi cho ba script A. Ba execution receipt ghi exit 0. Đây là xác minh tài liệu/binding; không chứng minh model thật sự hiểu hết văn bản, không audit lại toàn bộ event log. [Tổng hợp lịch sử](sources/narrative-lab/research/youtube-content-optimization/rewrites/31-independent-blind-review.md) ghi một critic mới mỗi truyện, đọc cả A/B/C trong gói ẩn điều kiện. S3/S4 được áp dụng cùng bảng chấm rubric riêng; các tổng dưới đây là tổng Narrative từ `ratings.csv`, không phải tổng do riêng skill S3 quy định.

Hai file rubric **khác hash**: bản YCIEL thay liên kết calibration ở L174 thành lời dẫn tự chứa. Đối chiếu toàn văn cho thấy chỉ dòng điều hướng đó khác; N01–N10, neo và trọng số giữ nguyên. [Diff rubric](rubric-navigation-only.diff) bảo toàn khác biệt này, không chuẩn hóa hoặc sửa file đóng băng.

## Điểm mô tả trên cùng văn bản

| Script | Narrative lịch sử /100 | Lượt YCIEL hợp lệ | Tổng từng lượt YCIEL /100 | Trung vị YCIEL |
|---|---:|---:|---|---:|
|001|80,00|4|83,75; 86,25; 86,25; 88,75|86,25|
|002|86,25|1|91,25|91,25|
|003|91,25|2|97,50; 97,50|97,50|

[CSV 30 dòng](narrative-anchor-comparison.csv) giữ đủ N01–N10 cho mỗi script, trọng số, neo lịch sử, evidence/counterevidence nguyên văn, số dòng CSV nguồn, phân bố và ID các lượt hợp lệ. `75:3;100:1` nghĩa là ba lượt chọn 75 và một lượt chọn 100. CSV dùng dấu chấm thập phân; đường dẫn lượt YCIEL được xác định bằng `pilots/option-a-repeatability-01/attempts/<ID>/output.json` từ gốc research. [JSON tổng hợp](comparison-summary.json) dùng số tính lại từ raw. Lượt 002/r2 invalid không được đưa lại vào thống kê.

Những chiều có ít nhất một neo YCIEL khác lịch sử:

| Script | Chiều | Neo lịch sử | Phân bố neo YCIEL |
|---|---|---:|---|
|001|N04 — lựa chọn và đánh đổi|75|100 × 4|
|001|N05 — tò mò và căng thẳng nhỏ|75|100 × 4|
|001|N07 — chiều sâu cảm xúc|75|50 × 1; 75 × 3|
|001|N08 — ngôn ngữ và lời kể|75|75 × 3; 100 × 1|
|002|N01 — động cơ và độ khả tín nhân vật|75|100 × 1|
|002|N06 — diễn tiến câu chuyện|75|100 × 1|
|003|N01 — động cơ và độ khả tín nhân vật|75|100 × 2|
|003|N05 — tò mò và căng thẳng nhỏ|75|100 × 2|

Các chiều còn lại trùng neo trong những lượt quan sát. Đây không phải 30 mẫu độc lập. Một lượt hợp lệ của 002 không cho biết độ lặp; hai lượt 003 trùng nhau, với chín chiều ở 100, vẫn có nguy cơ dồn điểm về trần. Không dùng bảng để xếp hạng ba thể loại, tính “uplift”, ICC/kappa hoặc kết luận chất lượng gần hoàn hảo.

## Nhận xét trùng và phần cần giữ lại

Đây là đối chiếu chọn lọc của coordinator sau khi đọc kết quả, không phải mã hóa semantic agreement đầy đủ hoặc review mù mới. Tham chiếu YCIEL ở [nhận xét pilot](../../pilots/option-a-repeatability-01/editorial-observations.md) và raw của các lượt ghi trong CSV.

| Script | Review lịch sử trên A | YCIEL hợp lệ | Ý nghĩa biên tập giới hạn |
|---|---|---|---|
|001|[F06](sources/narrative-lab/research/youtube-content-optimization/rewrites/review-01/Review.md): L81–89, nhánh môi trường tách chốt đơn khỏi xuất hàng|r1–r4 cùng nêu L85–87|Cả hai gói chú ý đến cùng cơ chế ngắt mạch. Vẫn phải giữ giới hạn “tập kết chưa chứng minh tái chế”.|
|001|F05: L55–57, L69–73, chưa nói rõ điều kiện bán riêng đáng công hơn giao lô và khi nào dừng chờ|Không xuất hiện trong danh sách issue ưu tiên của bốn lượt hợp lệ|Một vấn đề đáng giữ từ review cũ. Không kết luận YCIEL hoàn toàn không nhận thấy: evidence/rationale khác không được mã hóa đầy đủ.|
|002|[S02-02](sources/narrative-lab/research/youtube-content-optimization/rewrites/review-02/Review.md): L103–105 chuyển nhanh giữa vốn và tiền thứ Sáu|r1 nêu cùng đoạn, đề nghị gắn ba số vào đúng loại tiền/kỳ|B002 đã có cách tách đoạn để owner so ngay; chưa cần viết thêm phương án.|
|002|S02-03: L35–39 giải thích lặp trước hành động rút tờ mái; N01/N07 counterevidence còn nhắc lời giải nghĩa ở L101|r1 ưu tiên L101 cùng vấn đề quyết toán|Khác thứ tự ưu tiên; không nên gọi lời khuyên L101 là phát hiện hoàn toàn mới.|
|003|[S03-03](sources/narrative-lab/research/youtube-content-optimization/rewrites/review-03/Review.md): L113–115 dồn điều kiện thử việc và đón con|r1/r2 nêu câu nén chủ thể ở L113|Chung vùng khó đọc, phạm vi chẩn đoán khác nhau; gợi ý YCIEL cụ thể ở cấp câu.|
|003|S03-02: L7–15 đổi mốc thời gian; N08 giữ neo 75|Cả hai lượt YCIEL cũng giữ N08=75 nhưng ưu tiên L113 và những câu khác|Trùng điểm không đồng nghĩa trùng lời khuyên, chưa đo người nghe bị vướng chỗ nào.|

Giá trị quan sát được của YCIEL là output có locator, quote có thể kiểm và đề xuất cục bộ. Bằng chứng hiện tại chưa đủ để thêm một lớp chấm điểm bắt buộc vào workflow. Nên dùng những finding đã có để owner quyết định, rồi chỉ ghi usefulness từ phản hồi thực. Chưa đo thời gian tiết kiệm, chi phí tiền, chất lượng bản sửa hoặc lợi ích tăng thêm của YCIEL.

## Vì sao đây chưa phải đối chứng tương đương

| Điều kiện | Review lịch sử | Pilot YCIEL |
|---|---|---|
|Văn bản A|Đúng ba hash trên|Đúng ba hash trên|
|Ngữ cảnh|Một critic đọc ba biến thể A/B/C mỗi truyện; source context và oracle mô phỏng|Một script mỗi phiên; brief/packaging của human packet; không nhận các biến thể hoặc review cũ|
|Phạm vi|S3/S4, Narrative, Integrity, YouTube, C1 và preference|Narrative; integrity/production NOT_ASSESSED, market/CTR/retention NE|
|Cấu hình yêu cầu|gpt-6.2-astra/high|gpt-6.1-sol/high với chỉ dẫn ai_engineer|
|Cấu hình thực phục vụ|UNKNOWN|UNKNOWN|
|Giao đầu vào|Bộ 001 đọc qua tool; 002/003 inline|Inline, cùng prompt mỗi lần lặp của một script|
|Số lần|Một critic cho mỗi bộ ba biến thể|4/1/2 lượt hợp lệ, cohort dừng sớm|

Chưa kiểm soát model, ngữ cảnh so sánh, gói thông tin, nhiệm vụ và cách giao input. Vì vậy điểm cao hơn chỉ mô tả sự khác nhau của đánh giá; không chứng minh YCIEL chính xác hơn, hào phóng hơn do riêng model nào, hoặc làm kịch bản tốt lên. Không có ground truth để quyết critic nào đúng. Đối chứng workflow có kiểm soát và usefulness của owner đều **NOT_RUN**; việc tìm được comparator cùng văn bản không tự hoàn tất các phép đo đó.

## Lượt AI tư vấn thị trường là bằng chứng khác

Đã kiểm `raw-final.json` với hash `0af70025c9d8ba756100316b7a2694addd54f2f1653e97f3d8056e946492cd03`, binding prompt/input-freeze/schema và bảy input files của [lượt tư vấn đã có](sources/narrative-lab/research/youtube-content-optimization/phase-13-validation/market-listener-review/report.md). Receipt ghi một reviewer, exit 0; requested product_manager, gpt-6.1-sol/medium; actual UNKNOWN. Lượt này đọc **B001/B002/C003**, không đọc chính ba A/v2 để so trong bảng trên.

Thứ tự B002 → C003 → B001 là khuyến nghị dành công biên tập của AI theo lăng kính giả định. Không dùng nó làm kiểm chứng điểm YCIEL trên A, phản hồi owner, tỷ lệ thích hoặc market winner. Không tái kiểm nguồn thị trường ngoài packet trong lượt đối soát này; không nhập các phát biểu về reach/views/thị hiếu làm sự thật đã xác minh.

## Quy trình hiện hành và lịch sử

[Quyết định owner](sources/narrative-lab/research/youtube-content-optimization/phase-13-validation/owner-review.md) đã chọn **OWNER_ONLY_REVIEW**, bỏ tuyển người nghe/audio/coder và giao riêng đúng một lượt AI tư vấn đã hoàn tất. B001/B002/C003 vẫn là khuyến nghị; cả ba còn **PENDING_OWNER_REVIEW**. Owner không cần làm panel, chấm lại 30 chiều hoặc gọi reviewer mới để đưa ra lựa chọn biên tập. Phản hồi sau này ghi **OWNER_EDITORIAL_JUDGMENT**, không đưa vào participant CSV hay biến thành audience validation.

Những tài liệu YCIEL trước bản đối soát này chỉ đã mở reviewer v1 và vì vậy ghi “chưa có S3/S4 cùng hash”. Đó là snapshot khả năng quan sát lúc ấy, không phải kết luận còn đúng về toàn kho. Bản này bổ sung comparator đã có; giữ nguyên raw, protocol, kết quả và các receipt cũ. Gói human/panel cũ được supersede về bước làm tiếp bởi [owner handoff](owner-handoff.md); không dùng sửa đổi này để hồi tố pilot thành hoàn tất.

## Kiểm tra và giới hạn bàn giao

[192 phép đối soát](evidence-checks.json) đạt theo phạm vi hash, receipt, mapping, khoảng dòng ghi nhận, trọng số và số học. [Lần kiểm đầu](evidence-checks-attempt-01.json) được giữ lại: phát hiện hai hash rubric khác nhau thực sự và cách nhóm diff kỳ vọng quá thô; lần kiểm cuối mô tả đúng khác biệt, không sửa dữ liệu để đạt. Hai lỗi cú pháp của lệnh trích xuất trước đó xảy ra trước khi ghi dữ liệu và được ghi trong receipt.

[Kiểm artifact cuối](artifact-verification.json) ghi link, dữ liệu dẫn xuất, bảo toàn các file YCIEL có trước và hash nguồn được chọn. Không chạy lại harness của cohort vì không đổi hành vi/code. Không audit toàn repository Narrative Lab hoặc suy task khác không sửa gì; repository đó có hoạt động đồng thời. Không gọi đây là kiểm định ngữ nghĩa, kiểm chứng khán giả hoặc xác nhận dự báo. Registry 14 protocol gốc và các lượt invalid vẫn giữ nguyên.
