# Narrative Quality Rubric — v0.1 frozen

Mục đích: phân biệt chất lượng kể chuyện với tính đúng của một bài giải thích. Đây là thang đánh giá biên tập do lab đề xuất, chưa phải thang đo đã kiểm định. Trạng thái hiện tại: **frozen sau hai vòng calibration có giới hạn**; xem calibration/adjudication.md và calibration/final-freeze.json. Hai reviewer còn bất đồng đáng kể, chưa chứng minh reliability/validity. Không sửa tiêu chí theo experiment chính. Tài liệu này không thay đổi [Script Quality & Integrity v0.1](script-quality-rubric.md), EXP-001 hoặc điểm đã có.

## Cách sử dụng

Hai hồ sơ đánh giá tách riêng: **Narrative Quality /100** theo tài liệu này và **Script Quality & Integrity /100** theo rubric Phase 00. Không cộng, lấy trung bình hoặc đổi thành một tổng điểm chung. CF-01…08 của rubric cũ tiếp tục áp dụng: confirmed critical failure → FAIL, kể cả khi Narrative Quality cao; nghi vấn chưa đủ bằng chứng → HOLD. Với vòng narrative thuần túy, chưa có packet thì ghi integrity **chưa đánh giá**, không ngầm PASS.

Chấm theo brief, thể loại và phạm vi artifact đã khóa. Trước chấm ghi ID/hash, reviewer, mức che condition, phần dữ liệu được xem. Dẫn đoạn P01/P02… theo các đoạn tách bằng dòng trống, loại tiêu đề; hoặc heading + số đoạn nếu script có chương. Một nhận xét quan trọng cần locator, hành vi/câu chữ cụ thể và lý do gắn với anchor. Không gọi văn bản “hay”, “chân thật”, “tự nhiên” hoặc “gây tò mò” mà không chỉ bằng chứng.

Dùng mức neo 0/25/50/75/100%; chọn mức cao nhất được **toàn bộ** mô tả hỗ trợ, không nội suy. Điểm = trọng số × mức/100; giữ hai chữ số thập phân. `NE` nghĩa là không đủ evidence hoặc dimension không áp dụng cho brief, không đổi thành 0 và không tái phân bổ trọng số. Chỉ cộng tổng /100 khi đủ cả 10 chiều. Ghi riêng brief compliance, chất lượng và uncertainty. Điểm thấp trên một trích đoạn không tự chứng minh toàn kịch bản yếu.

“Cảm xúc”, “nhập vai”, “tò mò” và “ending impact” dưới đây là **cơ hội do văn bản tạo ra theo nhận định reviewer**, không là dữ liệu người nghe hay retention. Không gán trạng thái tâm lý cho khán giả thực. Ngôi hai không tự nhận điểm immersion; số chi tiết không tự nhận điểm world depth; một kết buồn không tự nhận điểm emotional depth.

| ID | Chiều | Trọng số |
|---|---|---:|
| N01 | Character Credibility & Motivation | 10 |
| N02 | World Depth & Specificity | 10 |
| N03 | Narrative Immersion | 15 |
| N04 | Conflict & Trade-offs | 10 |
| N05 | Curiosity & Micro-tension | 15 |
| N06 | Narrative Progression | 10 |
| N07 | Emotional Depth | 10 |
| N08 | Language & Narration | 10 |
| N09 | Setup & Payoff | 5 |
| N10 | Ending Impact | 5 |

**Tổng: 10 + 10 + 15 + 10 + 15 + 10 + 10 + 10 + 5 + 5 = 100.** Ví dụ N03 mức75 →11,25/15. Ví dụ đều là **SIMULATION do lab viết**, không phải trích nguồn hoặc kết quả đã thử với khán giả.

## N01 — Character Credibility & Motivation /10

**Definition:** nhân vật có mục tiêu, năng lực, giới hạn nhận thức và quan hệ đủ cụ thể để hiểu lựa chọn của họ. **Objective:** đánh giá quyết định có xuất phát từ một con người được thiết lập thay vì từ nhu cầu giải thích của tác giả. **Observable evidence:** mục tiêu trong hành động, thông tin nhân vật biết tại thời điểm chọn, kinh nghiệm nghề, lựa chọn khác khả thi, hành vi nhất quán hoặc sự thay đổi được chuẩn bị.

| Neo | Evidence cần có |
|---:|---|
| 0 | Không xác định được ai chịu quyết định chính hoặc điều họ muốn; hành động chỉ đưa người đọc qua các ý. |
| 25 | Có tên/nghề/mục tiêu được kể, nhưng quyết định quan trọng chưa nối được với thông tin, năng lực hoặc áp lực đã có. |
| 50 | Mục tiêu và ít nhất một ràng buộc cụ thể giải thích phần lớn lựa chọn; vẫn có một bước chuyển động cơ hoặc năng lực cần người đọc tự lấp. |
| 75 | Các bước ngoặt nối được mục tiêu → thông tin/ràng buộc → lựa chọn; năng lực có giới hạn, quan hệ ảnh hưởng hành vi; thay đổi quan trọng có nguyên cớ. |
| 100 | Đạt75; phương án không chọn cũng hợp với hoàn cảnh, thay đổi nhận thức được thể hiện bằng quyết định mới; nhân vật giữ khác biệt riêng mà không cần giải thích lại động cơ. |

**Positive example:** người giữ kho đã từng mất phiếu nhận; lần này chị kiểm chữ ký trước khi giao hàng dù đồng nghiệp giục về. **Negative example:** người mới chưa từng làm nghề sửa một lỗi khó ngay lần đầu chỉ vì người kể nói anh quyết tâm. **Failure modes:** quá khứ được thêm sau để hợp thức hóa hành động; thoại giải thích tính cách; nhân vật luôn đúng; người phụ chỉ là công cụ. **Limitations:** không chẩn đoán tâm lý; nhân vật phi lý vẫn có thể khả tín nếu nguồn áp lực/thiếu thông tin được xây. **Genres:** economic/career/life/social/psychological narratives; documentary chỉ nhận động cơ được chứng cứ hỗ trợ hoặc ghi interpretation. Giáo dục có nhân vật minh họa dùng stakes nhỏ; giải thích thuần khái niệm không có nhân vật có thể NE thay vì bị ép thành drama.

## N02 — World Depth & Specificity /10

**Definition:** thế giới có quy trình, quan hệ và ràng buộc vật chất/xã hội tác động lên những gì nhân vật làm được. **Objective:** phân biệt chi tiết tạo hệ quả với trang trí làm văn bản có vẻ đã nghiên cứu. **Observable evidence:** thứ tự công việc, giới hạn thời gian/công cụ, quan hệ với khách/đồng nghiệp, chi phí bị bỏ quên, cách quy tắc được thử trong hành động.

| Neo | Evidence cần có |
|---:|---|
| 0 | Bối cảnh chỉ là nhãn; sự kiện có thể đặt ở mọi nghề mà không đổi cơ chế. |
| 25 | Có đồ vật/thuật ngữ/giá, nhưng chúng không giới hạn hoặc làm thay đổi quyết định. |
| 50 | Có một quy trình và ràng buộc nghề thực sự tham gia xung đột; một phần môi trường vẫn dựa trên khái quát chung. |
| 75 | Nhiều chi tiết được chọn vì tác động lên hành động; các quan hệ, công việc và giới hạn nhất quán; dữ liệu không chiếm chỗ của câu chuyện. |
| 100 | Đạt75; thế giới phản ứng có hệ thống khi nhân vật đổi lựa chọn; chi tiết phục vụ hơn một chức năng mà không tạo cảm giác catalog, và điều chưa biết được giữ đúng phạm vi. |

**Positive:** quầy trả sách chỉ mở lúc người làm ca đã lên xe; việc trả đúng hạn trở thành vấn đề phối hợp chứ không phải thiếu thiện chí. **Negative:** kể tên loại giấy, màu kệ và mã bút nhưng không vật nào ảnh hưởng hành động. **Failure modes:** jargon thay hiểu nghề; liệt kê quy trình; chi tiết sai được kể tự tin; nhầm số lượng với chiều sâu. **Limitations:** rubric narrative không xác minh factual accuracy; chi tiết phải được audit riêng. **Genres:** mọi narrative có bối cảnh; abstract education có thể dùng mô hình rõ quy tắc, không buộc phải dựng xã hội thu nhỏ.

## N03 — Narrative Immersion /15

**Definition:** thông tin đến theo một điểm nhìn có vị trí, nhiệm vụ, hiểu biết và hạn chế, giúp người đọc theo được trải nghiệm thay vì chỉ tiếp nhận kết luận. **Objective:** kiểm mức gắn giữa lời kể và việc đang diễn ra. **Observable evidence:** người đọc biết nhân vật đang làm gì, cần gì, chưa biết gì; chi tiết cảm giác chọn lọc; kiến thức được gặp qua nhiệm vụ; chuyển điểm nhìn có tín hiệu.

| Neo | Evidence cần có |
|---:|---|
| 0 | Chỉ có kết luận/khái niệm; không định vị được trải nghiệm hoặc nhiệm vụ nào. |
| 25 | Có lời mời “hãy tưởng tượng/bạn là” hoặc một cảnh mở, sau đó rời điểm nhìn để giảng giải dài. |
| 50 | Có chuỗi hoạt động và điểm nhìn cơ bản ổn định; exposition thường xuyên tạm dừng trải nghiệm để giải thích. |
| 75 | Kiến thức chủ yếu đến qua việc nhân vật làm/nhận ra; độc giả theo được vị trí, nhiệm vụ và giới hạn thông tin; đoạn giải thích trở lại hành động có chức năng. |
| 100 | Đạt75; tiết lộ thông tin ăn khớp thời điểm nhân vật có thể biết; chi tiết cảm giác/quan hệ làm thay đổi cách hiểu lựa chọn; không cần chỉ dẫn độc giả phải cảm thấy thế nào. |

**Positive:** người trực tìm chiếc chìa khóa đúng lúc cửa xe giao hàng đóng lại; người đọc biết vì sao vài giây có giá trị. **Negative:** mở bằng “bạn bước vào”, rồi ba đoạn định nghĩa không liên hệ với nhiệm vụ. **Failure modes:** ngôi hai cưỡng ép; cảm giác bày sẵn; POV biết điều chưa thể biết; cảnh phục vụ minh họa nhưng không tiến triển. **Limitations:** là reading hypothesis, không chứng minh cảm giác nhập vai của người nghe; người đọc có kinh nghiệm khác nhau. **Genres:** ngôi một/hai/ba đều có thể đạt; documentary hoặc bài giáo dục dùng điểm nhìn điều tra/giải bài toán, không nhất thiết đóng vai nhân vật hư cấu.

## N04 — Conflict & Trade-offs /10

**Definition:** có những mục tiêu, giá trị hoặc giới hạn không thể đồng thời thỏa mãn mà không chịu chi phí. **Objective:** phân biệt một bài toán có lựa chọn với biến cố chỉ được vượt qua bằng thiện chí. **Observable evidence:** phương án, chi phí được chọn và không chọn, người chịu hệ quả, giới hạn không bị bỏ khi thuận tiện.

| Neo | Evidence cần có |
|---:|---|
| 0 | Không có trở ngại/lựa chọn liên quan câu hỏi chính; mọi mục tiêu cùng đạt mà không có cơ chế. |
| 25 | Có vấn đề được thông báo nhưng giải pháp hiển nhiên, không có cái giá hoặc lựa chọn khả tín khác. |
| 50 | Một lựa chọn buộc mất một lợi ích; hậu quả còn nhanh hoặc đơn giản so với quy tắc đã đặt. |
| 75 | Lựa chọn chính có ít nhất hai hướng có lý; chi phí hiện ra trong hành động và làm đổi hoàn cảnh/quan hệ; giải pháp không xóa mọi ràng buộc. |
| 100 | Đạt75; hệ quả của lựa chọn trước làm khó lựa chọn sau, người chịu chi phí được nhìn thấy; kết giữ được mâu thuẫn cần thiết mà không tạo bế tắc giả. |

**Positive:** mở cửa phòng đọc muộn giúp người làm ca tối, nhưng người trực phải tìm người thay ca chứ không tự có thêm thời gian. **Negative:** nhân vật chấp nhận mọi đề nghị, làm thêm vô hạn và không mất gì. **Failure modes:** villain tiện lợi; drama phóng đại; người khác gánh chi phí nhưng lời kể bỏ qua; dilemma giả khi có giải pháp rõ bị giấu. **Limitations:** xung đột đời thường hoặc giữa hai cách giải bài toán vẫn đủ; không yêu cầu tai nạn, khủng hoảng hay đối đầu lớn. **Genres:** mọi narrative; giáo dục có thể là đánh đổi độ chính xác/chi phí/thời gian hoặc lựa chọn phương án trong ví dụ.

## N05 — Curiosity & Micro-tension /15

**Definition:** văn bản tạo câu hỏi cụ thể, có lý do chưa trả lời, rồi dùng thông tin/diễn biến mới cập nhật câu hỏi. **Objective:** phân biệt bất định có cơ chế với hook mơ hồ hoặc giấu lời giải tùy tiện. **Observable evidence:** điều người đọc muốn biết tiếp, ai biết gì, thời điểm tiết lộ, biến đổi rủi ro, closure của open loops.

| Neo | Evidence cần có |
|---:|---|
| 0 | Không có điều chưa biết gắn với nhiệm vụ hoặc luận điểm; kết quả chỉ được thông báo nối tiếp. |
| 25 | Có câu hỏi/hook nhưng không được theo đuổi; lời hứa chỉ mang tính giật gân. |
| 50 | Câu hỏi chính có tiến triển và ít nhất một bất định cục bộ; một số câu hỏi dựa vào giấu thông tin đã có hoặc lặp lại điều người đọc đã biết. |
| 75 | Bất định đến từ ràng buộc/lựa chọn; mỗi tiết lộ quan trọng đổi dự đoán hoặc câu hỏi tiếp; những lời hứa chính được trả hoặc mở có chủ đích rõ. |
| 100 | Đạt75; các câu hỏi cục bộ gắn vào câu hỏi trung tâm, payoff tương xứng với thời gian chờ; cắt lời quảng cáo “rồi bạn sẽ thấy” vẫn còn động lực theo dõi từ tình huống. |

**Positive:** người quản lý thấy hai phiếu nhận cùng số và chưa biết kiện hàng đã đi theo phiếu nào; từng lần kiểm loại một khả năng. **Negative:** “bí mật cuối cùng sẽ khiến bạn choáng” nhưng không xác định vấn đề cụ thể. **Failure modes:** liên tiếp câu hỏi tu từ; withheld fact mà POV đã biết; bí mật không có hệ quả; cliffhanger không được trả. **Limitations:** reviewer phải nêu câu hỏi bằng lời của mình và locator, không đo retention. **Genres:** kể chuyện, điều tra và giáo dục theo câu hỏi; bài giải thích có thể tạo tò mò từ một kết quả phản trực giác, không bắt buộc mystery.

## N06 — Narrative Progression /10

**Definition:** các phần làm thay đổi hoàn cảnh, hiểu biết hoặc quan hệ theo quan hệ có thể theo dõi. **Objective:** phân biệt hành trình phát triển với danh sách sự kiện hoặc kiến thức. **Observable evidence:** entry/exit state, bước ngoặt, tác động của đoạn trước lên đoạn sau, chức năng chương và deletion test.

| Neo | Evidence cần có |
|---:|---|
| 0 | Không có tiến triển; đảo thứ tự các phần không làm đổi cách hiểu. |
| 25 | Có mốc thời gian/chương nhưng chủ yếu lặp trạng thái hoặc đổi đề tài. |
| 50 | Có trạng thái đầu, biến đổi và kết; ít nhất một đoạn nối chỉ bằng “sau đó” hoặc thiếu hệ quả tiếp nối. |
| 75 | Mỗi phần lớn đổi state/knowledge/relation; biến đổi trước tạo điều kiện cho phần sau; nhịp đặt thông tin phù hợp với quyết định chính. |
| 100 | Đạt75; các bước phát triển tích lũy và không thay thế tùy ý; khi bỏ một đoạn quan trọng có thể chỉ rõ quan hệ/hiểu biết bị mất, không có escalation chỉ để tăng cường độ. |

**Positive:** lần ghi nhận sai khiến nhân vật đổi cách nhận hàng; cách mới sau đó bộc lộ vấn đề khác về phân công. **Negative:** mỗi chương cùng một lỗi rồi cùng một bài học, người và hoàn cảnh không đổi. **Failure modes:** chia chương để che thiếu tiến triển; liên tục thêm ngoại cảnh; state table chỉ đặt sau outline; kết nhảy qua phần khó. **Limitations:** cấu trúc phi tuyến vẫn đạt nếu quan hệ được tái dựng rõ; không áp thang thăng tiến nghề cố định. **Genres:** mọi narrative; educational progression là thay đổi mô hình hiểu biết qua bài toán có logic, không là tăng số định nghĩa.

## N07 — Emotional Depth /10

**Definition:** những điều nhân vật giữ/mất, quan hệ và phản ứng chứa ý nghĩa vượt thông báo cảm xúc trực tiếp. **Objective:** tìm tính cụ thể và mâu thuẫn trong trải nghiệm, không thưởng mức bi kịch. **Observable evidence:** hành động nhỏ, sự im lặng/thoại, lựa chọn giữa các giá trị, phản ứng thay đổi qua hành trình.

| Neo | Evidence cần có |
|---:|---|
| 0 | Không xác định được điều quan trọng với nhân vật, hoặc cảm xúc được tuyên bố trái tình huống. |
| 25 | Chủ yếu gọi tên buồn/vui/tự hào; trải nghiệm có thể thay cho bất kỳ ai. |
| 50 | Có một phản ứng cụ thể gắn với điều nhân vật coi trọng; cách diễn giải còn đơn tuyến hoặc được giải thích lại. |
| 75 | Hành động/quan hệ làm rõ giá trị đang bị thử; phản ứng có sắc thái và nhất quán; lời kể để khoảng trống hợp lý cho người đọc tự diễn giải. |
| 100 | Đạt75; một chi tiết hoặc lựa chọn sau làm thay đổi nghĩa của điều đã có, giữ được hai cảm xúc/giá trị cùng tồn tại mà không cần độc thoại tổng kết. |

**Positive:** người mẹ không hỏi số người đến buổi đọc; bà gỡ tờ lịch trực có tên con để cất vào ngăn kéo. **Negative:** sau mỗi biến cố, narrator nói nhân vật học được bài học sâu sắc nhưng hành vi không đổi. **Failure modes:** gọi tên cảm xúc thay xây tình huống; đạo đức áp đặt; đau khổ làm công cụ; lãng mạn hóa lao động không lương. **Limitations:** không suy ý định tác giả hoặc tình trạng tâm thần; một bài giáo dục ngắn có thể chủ đích tiết chế, chỉ chấm stakes nhận thức và sự quan tâm phù hợp brief, không buộc tâm lý tiểu thuyết. **Genres:** life/career/social/psychological; nonfiction cần phân biệt hành vi được ghi nhận với động cơ suy diễn.

## N08 — Language & Narration /10

**Definition:** lời dẫn tiếng Việt diễn đạt rõ trải nghiệm/kiến thức, có nhịp và điểm nhìn nhất quán khi được hình dung như lời nói. **Objective:** kiểm khả năng theo câu, số liệu và chuyển thông tin mà không biến thành văn bản báo cáo. **Observable evidence:** động từ cụ thể, câu ngắn/dài có chức năng, thuật ngữ được giải thích đúng lúc, thoại có mục đích của người nói, chuyển đoạn qua hành động hoặc vấn đề mới.

| Neo | Evidence cần có |
|---:|---|
| 0 | Câu gây hiểu sai hoặc khó theo chuỗi hành động; ngôn ngữ không đáp ứng đối tượng trong brief. |
| 25 | Hiểu ý chính nhưng lặp cấu trúc, sáo ngữ, thuật ngữ hoặc nhiều số liên tiếp làm đứt mạch. |
| 50 | Phần lớn câu rõ, giọng phù hợp; vẫn có đoạn giải thích nặng, thoại cho khán giả hoặc chuyển đoạn máy móc. |
| 75 | Câu chọn động từ/chi tiết chính xác, thay nhịp có chức năng; lượng số/thuật ngữ được chia theo nhu cầu, thoại và chuyển đoạn phục vụ điểm nhìn. |
| 100 | Đạt75; đoạn khó được tổ chức để người nghe theo mà không cần nhìn bảng; cắt lời giải thích lặp không làm mất nghĩa, cảm xúc có khoảng thở; không phụ thuộc một công thức tu từ lặp xuyên bài. |

**Positive:** “Chị đếm lại. Một túi còn thiếu. Người giao hàng đã xuống cầu thang.” **Negative:** “Không chỉ là một nhiệm vụ, đây còn là hành trình vượt qua mọi giới hạn” không thêm thông tin về việc gì đang xảy ra. **Failure modes:** cấm từ máy móc; bắt mọi câu ngắn; đổi số thành chữ nhưng không giảm tải; triết lý cuối mỗi chương; gán giọng “AI” chỉ từ một cụm từ. **Limitations:** nhận định trên chữ chưa đo khả năng nghe; thống kê sentence length cần mô tả cách tách, estimated duration cần công thức/tốc độ giả định. **Genres:** tất cả, chuẩn register tùy khán giả; transcript có lỗi ASR không tự là lỗi tác giả.

## N09 — Setup & Payoff /5

**Definition:** kết quả hoặc chi tiết trở lại có điều kiện thiết lập từ trước và bổ sung nghĩa. **Objective:** kiểm cảm giác công bằng của tiết lộ/giải pháp, không buộc mọi đồ vật phải thành biểu tượng. **Observable evidence:** cặp setup/payoff với hai locator, quy tắc được giữ, chi tiết hiện tại phục vụ cả chức năng ban đầu và trở lại.

| Neo | Evidence cần có |
|---:|---|
| 0 | Giải pháp/kết quả then chốt phụ thuộc điều kiện mới chưa được thiết lập. |
| 25 | Có nhắc lại nhưng chỉ lặp thông tin; lời hứa quan trọng bị bỏ. |
| 50 | Có cặp setup/payoff có thể truy, nhưng một yếu tố giải quyết hoặc payoff chính còn tiện lợi/chưa đủ nền. |
| 75 | Payoff chính được chuẩn bị đúng quy tắc; callback thay đổi hoặc mở rộng cách hiểu; các open loops quan trọng được xử lý. |
| 100 | Đạt75; setup có chức năng tự nhiên tại lúc xuất hiện, payoff dùng hệ quả từ hành động đã có và khiến một chi tiết cũ được đọc khác đi; không thêm biểu tượng thừa để đạt điểm. |

**Positive:** bìa sổ được chừa trống để người mới ký; cuối bài tên một người trước đó từ chối trực xuất hiện ở đó. **Negative:** người lạ mang chìa khóa dự phòng tới đúng lúc mà trước đó chưa có quan hệ hoặc quy tắc gửi chìa. **Failure modes:** callback cưỡng ép; nhắc lại được gọi payoff; giấu điều kiện để tạo twist; mọi chi tiết phải “trả”. **Limitations:** đoạn trích chỉ có setup chưa đến payoff có thể NE; không ép callback cho giải thích thuần túy, có thể dùng câu hỏi/định nghĩa ban đầu được giải đáp. **Genres:** mọi narrative, phạm vi là lời hứa của chính brief/tác phẩm.

## N10 — Ending Impact /5

**Definition:** đoạn kết trả hoặc biến đổi câu hỏi trung tâm bằng những gì hành trình đã tạo, để lại cách hiểu hoặc trạng thái có căn cứ. **Objective:** phân biệt kết có hệ quả với lời khuyên chung, twist hoặc thành công áp đặt. **Observable evidence:** điều đã đổi, điều chưa giải quyết, liên hệ với lựa chọn và chi tiết trước đó; kết có thể nói lại bằng một câu cụ thể.

| Neo | Evidence cần có |
|---:|---|
| 0 | Dừng đột ngột hoặc kết trái quy tắc/hành trình, không xác định được điều thay đổi. |
| 25 | Tóm bài học/khuyên chung hoặc tuyên bố thành công mà chưa được chuẩn bị. |
| 50 | Trả câu hỏi chính nhưng chủ yếu nhắc lại kết luận; còn một yếu tố quan trọng bị bỏ hoặc được giải thích thay cho hành động. |
| 75 | Câu trả lời và trạng thái cuối phát sinh từ lựa chọn trước; kết phân biệt điều đạt/chưa đạt, có chi tiết cụ thể hoặc thay đổi nhận thức đủ rõ. |
| 100 | Đạt75; câu hỏi đầu được nhìn lại theo cách mới từ hệ quả đã xây, ending giữ được giới hạn và mâu thuẫn có căn cứ, không cần một đoạn triết lý để nói người đọc phải nghĩ gì. |

**Positive:** buổi đọc vẫn vắng, nhưng nhân vật sửa giờ trên lịch thay vì in thêm tờ rơi; thất bại đã làm đổi giả thuyết của chị. **Negative:** “Từ đó mọi người đều hiểu sức mạnh của sự sẻ chia” trong khi chưa có hành động nào thay đổi. **Failure modes:** sermon cuối; kết mở vì chưa viết xong; ép thăng tiến; twist giải quyết thay nhân vật; dùng bất định để né dữ kiện. **Limitations:** không đo sự nhớ/cảm xúc sau nghe; ending giáo dục có thể chỉ là một câu trả lời chính xác hoặc giới hạn mô hình được nhận ra, không bắt buộc bittersweet. **Genres:** mọi narrative, cùng chức năng ở thể loại giáo dục nhưng mức stakes tương xứng.

## Phiếu đánh giá bắt buộc

Ghi một dòng mỗi chiều: ID; mức neo; điểm có trọng số; locator evidence; counterevidence hoặc lý do chưa lên mức kế; confidence định tính. Thêm: tổng hoặc NE; brief compliance; critical status riêng; ít nhất hai điểm mạnh, hai hạn chế thật có locator (nếu không thấy đủ, nói không thấy, không tạo lỗi); tỷ lệ/đoạn exposition theo quy tắc được nêu nếu dùng; khả năng reviewer đoán condition và lý do **sau khi đã khóa điểm**.

Khi hai reviewer bất đồng, giữ raw score của từng người. Có thể báo trung bình mô tả cùng range nhưng không dùng trung bình để che CF/HOLD hoặc coi là verdict thống kê. Không sửa rubric theo output experiment chính. Calibration record nằm ở protocol (hồ sơ calibration ngoài gói này); bản này chỉ được gọi frozen khi coordinator lưu hash/time và disposition trước generation.

## Làm rõ cách áp dụng từ calibration — candidate revision 1

Những điểm này được thêm **trước experiment chính**, sau vòng calibration đầu; giữ nguyên weights và năm mức neo. Vòng đầu được bảo toàn, hai reviewer chấm lại độc lập trước final freeze.

- N01/N06: nhân vật chọn sai hoặc không nhận ra vấn đề vẫn có thể được xây hợp lý. Chấm tính chuẩn bị, động cơ và progression của câu chuyện; không đồng nhất chúng với quyết định đúng hay phát triển tích cực của nhân vật.
- N05/N09/N10: đối chiếu **lời hứa thực sự của văn bản**. Một kết thay đổi phương pháp hành động có thể hoàn chỉnh dù chưa giải đáp một nguyên nhân mà văn bản công khai chưa biết. Không mặc định kết mở đạt cao; phải có setup/hệ quả và cách xử lý điều còn mở. Không buộc một chẩn đoán hoặc câu trả lời mới nếu tác phẩm không hứa điều đó.
- N08: đánh giá diễn đạt, nhịp, lượng thông tin và cách theo dõi trên chữ. Chưa có hậu quả tiếp theo hoặc chưa có người trả lời không tự là lỗi ngôn ngữ; chỉ trừ khi chỉ rõ việc đó làm câu/đoạn khó hiểu hoặc chức năng chuyển thông tin thất bại. Không dùng mức độ đầy đủ của plot làm tiêu chí thay N08.
- N07: stakes nhỏ được đánh giá trong brief nhỏ; không đòi quá khứ gia đình hoặc bi kịch mới có chiều sâu. Đồng thời, một vật thể cá nhân hoặc sự im lặng không tự cho evidence cảm xúc: phải chỉ được giá trị/quan hệ được thử hoặc đổi nghĩa ở hai vị trí cụ thể.

Các điểm còn phụ thuộc judgment phải giữ bất đồng, không được sửa raw score để có đồng thuận. Đây là calibration vận hành, chưa là kiểm định độ tin cậy hoặc validity.
