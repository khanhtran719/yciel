# Bàn giao ba kịch bản đã được duyệt

Ngày ghi nhận: 10/12/2026, Asia/Ho_Chi_Minh. **OWNER_EDITORIAL_ACCEPTANCE**.

Owner đã đọc ba bản trong cuộc trò chuyện YCIEL và xác nhận:

> Tôi duyệt cả ba bản. Tiếp tục bước tiếp theo đi.

[Bản ghi duyệt](owner-acceptance.json) lưu nguyên câu trả lời và gắn đúng các hash dưới đây. Phần cuối 003 đã được cung cấp bổ sung sau khi lượt hiển thị đầu bị cắt, kết thúc bằng “Hết bản 003.”. Không có yêu cầu sửa tiếp, điểm số hoặc nhận xét chi tiết kèm quyết định. Không cần xin lại việc duyệt ba script này.

| Script | Bản chính xác đã duyệt | SHA-256 |
|---|---|---|
|001 · Kiện hàng có hai địa chỉ|[B001-v2-YCIEL](../B001-v2-YCIEL-for-approval.md)|`8734db753824ad2bd2ffdb60562113208558bda04343ec710dce4e3ec0854abc`|
|002 · Hẹn trả vào thứ Sáu|[B002-v2](../B002-v2-for-approval.md)|`a470ca3bd367fe49e015948ab7b7d566886c3bc0abf9016d8ed9a44056105b71`|
|003 · Tấm ảnh Vân gửi thay cho một lời nhờ|[C003-v2](../C003-v2-for-approval.md)|`58a4a8e2d56929008e26d61e07498ec90703987dcfcc2ec20a213e435e59b742`|

Các tên file `for-approval` được giữ để bảo toàn đường dẫn và bằng chứng; trạng thái hiện hành là đã được duyệt. Nội dung và bytes không đổi sau lời duyệt. Bản sửa về sau phải có phiên bản riêng; sự chấp nhận này không tự chuyển sang hash khác.

## Tài liệu để tiếp nhận

[accepted-artifact-bundle.json](accepted-artifact-bundle.json) là manifest bổ sung cục bộ, không phải payload thay thế export v1 của Narrative Lab hay state của foundation. Mọi trường đường dẫn artifact trong JSON tính từ **`research/youtube-content-intelligence/` ở gốc workspace YCIEL**; trường nguồn bên ngoài có path base riêng được ghi rõ. Khi di chuyển, giữ cấu trúc tương đối cùng các file được tham chiếu và kiểm lại hash.

Manifest nối mỗi script với brief riêng, simulation oracle, source context, nhận xét sửa, diff và receipt đã có. Bên nhận bắt đầu từ script cần dùng cùng tài liệu của chính script đó; không cần mở lại toàn bộ nghiên cứu. [Gói đọc bộ ba](../final-owner-review.md) tóm tắt thay đổi; [receipt trước duyệt](../portfolio-verification.json) lưu phạm vi tự kiểm và các giới hạn, không phải lượt review độc lập mới. [Kiểm bàn giao](verification.json) chỉ xác nhận file, liên kết, JSON và bảo toàn lịch sử.

## Đối soát bản 001 với Narrative Lab

Bản nguồn B001-v2 đã quan sát có hash **`08c73f63428f46fef1bafcf178b4da8c7c1f3451146a7ffbf49ab94f8c303f53`**, khác bản YCIEL được duyệt **`8734db753824ad2bd2ffdb60562113208558bda04343ec710dce4e3ec0854abc`**. [Snapshot nguồn](../alternatives/B001-v2-narrative-lab-observed.md), [manifest so sánh trước đó](../B001-source-comparison.json) và [diff nguồn → bản đã duyệt](B001-source-to-approved.diff) làm rõ khác biệt chỉ trong C5. Bản kết hợp giữ câu shop gia dụng khác của nguồn, chia riêng phép tính/chi phí đã chi và điều kiện chờ hai ngày rồi giao lô. Phần thân là 1.844 đơn vị cách trắng; bản nguồn là 1.849. Đây không phải thời lượng đọc đo được.

Tại lần đọc nguồn trong lượt bàn giao, 002 và 003 khớp hai hash đã duyệt ở đây. Bản ghi `OWNER_SELECTED_V2` của chat Narrative Lab gắn 001 với hash `08c73f…`; lời duyệt trong chat YCIEL gắn 001 với `8734db…`. Hai quyết định có provenance và đối tượng khác nhau; không gộp hoặc ghi đè một quyết định bằng quyết định kia. Nếu Narrative Lab tiếp nhận bộ đã duyệt ở đây, coordinator bên đó cần đăng ký bản YCIEL như một artifact riêng và giữ lịch sử bản nguồn. Không chép đè script cũ hoặc gắn approval này cho hash nguồn.

YCIEL chỉ chuẩn bị gói tại workspace này; không ghi vào Narrative Lab, không gửi tin hoặc điều khiển chat `01a259d8-819e-7923-91c7-5d170ef3f36f`. Bàn giao đã được chuẩn bị, chưa được gửi hay xác nhận tiếp nhận ở chat đó.

## Phạm vi nghiệm thu và điểm dừng

Việc owner chấp nhận nội dung ba kịch bản đã hoàn tất. YCIEL chưa import foundation state, chạy validator foundation hoặc cấp verdict G5. Nếu bên nhận đưa bộ này vào foundation, coordinator của state đó phải đối soát G4 hiện hành và provenance acceptance với đúng version/hash theo contract; không suy ra các gate tiền nhiệm từ lời duyệt. Đây là xử lý phiên bản/bằng chứng của bên nhận, không yêu cầu owner duyệt lại cùng nội dung.

Bộ này không nghiệm thu toàn bộ Phase 13, không cấp quyền xuất bản hoặc production admission. Review semantic trước đây là coordinator self-review; không có điểm mới, reviewer độc lập mới hoặc phép đo audience/usefulness/predictive validity. Các phép tính chỉ kiểm mô phỏng theo oracle: 001 so khoản thu thêm và chi phí thêm, không gọi là lãi toàn giao dịch; 002 tách 112 triệu chênh trước thuế/công quản lý, 120 triệu vốn cũ và 2 triệu chiều thứ Sáu; 003 giữ các giỏ chi phí khác nhau, không gọi chênh số dư là lợi thế tiết kiệm đã đo.

Pilot vẫn **STOPPED_INCOMPLETE**; audio/audience recruitment không mở lại, 14 protocol gốc và raw/invalid/lock giữ nguyên. Hoàn tất ở bước giao bản đã duyệt và hồ sơ tiếp nhận. Không tự mở thêm video, benchmark hoặc nền tảng mới.
