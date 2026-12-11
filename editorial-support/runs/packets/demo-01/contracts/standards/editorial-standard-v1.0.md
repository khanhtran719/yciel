# Editorial Standard v1.0

Đọc actual script trước verdict. Đây là tiêu chuẩn review nội bộ, không thay các rubric frozen, không thêm tổng điểm và không phải publication approval. Căn cứ E01/E02/E13–E18 tại [evidence map](evidence-to-standard-map.md).

## EDR1 — Độc lập và phiên bản

Critic do reviewer khác tác giả thực hiện: một agent với context độc lập hoặc một người thực sự đọc bản được giao. Tác giả tự đổi vai ở lượt sau vẫn là self-review. Một model khác không tự bảo đảm độc lập; cùng model với context mới cũng không là human review. Tối thiểu nhận brief đã chọn, actual draft với version/hash và điều kiện cần biết; không nhận điểm cũ hoặc kết luận mong muốn trước khi đọc. Sau nhận định văn bản, mở đúng nguồn/ledger để xét claim. Integrity auditor có thể nhận hồ sơ ngay vì oracle cần dữ liệu. Không gọi đây là double-blind.

Ghi file/version đã đọc, phạm vi toàn bản hay đoạn, tài liệu bổ sung, phương pháp, identity lượt review và hạn chế. Reviewer đọc draft không mặc nhiên review final. Nếu coordinator hậu kiểm sau sửa, gọi self-review. Một fresh final review chỉ cần khi thay đổi lớn làm nhận định cũ hết hiệu lực, lỗi quan trọng còn mở hoặc user yêu cầu; không lặp để lấy verdict thuận.

## EDR2 — Xét cả con người và cơ chế

|Cụm kiểm|Câu hỏi trực tiếp trên đoạn văn|
|---|---|
|Lời hứa/thể loại/tò mò|Câu hỏi được mở có tiếp tục kéo hành trình? Đọc theo own brief trước, mục tiêu lab sau nếu khác. Đoạn chưa trả lời có đáng theo dõi bằng văn bản? Không suy retention.|
|Nhân vật/tham vọng/tầm nhìn/experience gap|Có lý do tin mình làm khác, có cái giá riêng, lựa chọn có agency và sai đúng giới hạn? Người phụ có mục tiêu/quyền từ chối? Không thưởng protagonist luôn đúng.|
|Journey/world/belief/causality|Giai đoạn sau phụ thuộc trước ra sao? Thế giới có lịch riêng? Thành công/sai lầm để lại gì? Thay niềm tin được trả bằng trải nghiệm nào?|
|Nghề/kinh tế/thị trường/pháp lý|Chi tiết nào không thể chỉ thay tên ngành? Kiến thức có đổi quyết định, phát triển tiếp và đúng phạm vi nguồn? Nghĩa vụ có áp dụng đúng thời kỳ/mô hình?|
|Narration/immersion/nhịp|Quyền biết có nhất quán, ngôi hai có agency? Câu nào khó nghe, lặp reflection, quá thận trọng, giải thích sau cảnh đủ rõ, chuyển giai đoạn đột ngột?|
|Tiền/phục hồi/kết|Ai thu/chi khi nào; tăng trưởng có causal bridge; vốn/công/thu nhập khác nhau? Kết nhìn toàn hành trình và còn lựa chọn, hay áp bài học?|

Không cần mỗi chiều có finding hoặc điểm. Ghi đoạn tốt cần bảo vệ, counterevidence và đoạn không đủ căn cứ. So sản phẩm khác scope/concept/perspective là editorial comparison, không causal experiment; có thể tie/không so được. Giữ bất đồng nguyên văn và lý do coordinator chọn xử lý; không lấy đa số làm factual truth.

## EDR3 — Finding có thể hành động

Mỗi finding gồm **ID; severity; locator + version; problem; impact; proposed change; verification criterion; disposition**. Đề nghị sửa chức năng trước câu chữ; không viết lại toàn script nếu vài đoạn đủ. Có thể gộp lỗi cùng cơ chế để tác giả không phải xử lý hàng chục nhận xét lặp.

|Mức|Ý nghĩa và xử lý|
|---|---|
|Critical|Nguồn bịa, claim luật/fact sai có ảnh hưởng lớn, tiền/chronology/continuity mâu thuẫn làm sai quyết định, copy hoặc lẫn fact/fiction gây hiểu nhầm trọng yếu. Chặn final integrity tới khi sửa/thu hẹp. Nghi vấn trọng yếu chưa kiểm là HOLD, không gọi confirmed failure.|
|Major|Genre drift, nhân vật không đáng tin, recovery nhảy cóc, knowledge module hóa, scope/nhịp làm mất lời hứa đáng kể. Cần sửa chính hoặc disposition có lý do và giới hạn bàn giao rõ; không che bằng điểm cao.|
|Minor|Câu chữ, nhịp, lặp, rõ chủ thể ở mức cục bộ. Gom một lượt polish; không mở vòng review mới nếu không đổi kết luận.|

Severity theo tác động, không theo ngành: một lỗi chữ ở số tiền có thể Critical. Ví dụ giả định: `MAJ-01 / draft hash / C8 đoạn đầu`: hợp đồng mới xuất hiện nhưng cả năm đột ngột phục hồi; impact là hiểu sai cơ chế; change nối các đợt giao/thu và năng lực; verify lời kể giải thích được các mốc ledger mà không bịa một khách mua hết. Đây là ví dụ thiết kế, chưa là finding mới của 004.

## EDR4 — Sửa và hậu kiểm

Một lead writer quyết định một vòng revision chính dựa trên các lỗi tác động cao. Giữ draft và raw critique, log nhận/sửa/từ chối có lý do. Sau sửa kiểm điểm đã nêu cùng các phụ thuộc bị ảnh hưởng: một kỳ thanh toán đổi phải rà lại tiền/chronology/câu sau; một câu nói đơn giản không đòi chạy lại toàn audit.

Final integrity ghi **PASS trong phạm vi / FAIL / HOLD / NOT RUN**, oracle, version và limits. Không confirmed Critical mở trong phạm vi kiểm. HOLD trọng yếu chặn G4 tới khi có bằng chứng phù hợp hoặc claim/phạm vi được thu hẹp thực sự và kiểm lại; ghi giới hạn không tự giải phóng HOLD. Có thể giao bản partial để review nhưng không gọi final đã đạt gate. Với bản đủ G4 mà chưa có người đọc, human acceptance vẫn PENDING. Major chưa sửa phải nổi rõ để user quyết định, không tự nói đạt xuất bản.

Textual narration review chỉ đánh giá văn bản; time từ whitespace estimator là estimated duration, không số phút đọc thực. Khi có người đọc/nghe, lưu dữ liệu thực được phép dùng: phiên bản, thời lượng, chỗ vấp/mất mạch, người nghe hiểu gì và giới hạn mẫu. Lời hứa sẽ đọc không là dữ liệu. Không gán các phản ứng mong muốn cho khán giả chưa được hỏi.
