# Dừng khởi chạy và phân loại lỗi

Protocol đã quy định dừng mở thêm lượt khi output sai contract. 002/r2 vi phạm exact quote: L112 gốc bắt đầu `Anh kẻ…`, output ghi `anh kẻ…`. Đây là **khác viết hoa**, không phải sai vị trí hay bằng chứng bịa cảnh. [Diagnostic hậu kiểm](invalid-output-diagnostic.json) lưu phân loại; trạng thái INVALID và raw output giữ nguyên. Không dùng casefold để đổi lại kết quả sau khi đã xem điểm.

Tại lúc coordinator nhận lỗi, 003/r2 và 001/r4 đã khởi chạy. Chúng được thu kết quả trong cùng giới hạn, không có retry. Tổng đã mở tám lượt; bảy lượt còn lại không mở. [Stop record](stop-decision.json) ghi thời điểm quan sát; timestamps trong từng intent cho thấy thứ tự khởi chạy. Trạng thái dừng là do contract nghiên cứu đã khóa, không phải thiếu quyền của người dùng hoặc dịch vụ từ chối model.

Khuyến nghị cho một cohort tương lai: tách `exact_match`, `format_only_difference` và `unsupported_quote`; vẫn giữ quote gốc và locator, không tự sửa điểm. Quy tắc đó cần khóa trước dữ liệu cohort mới. Trong cohort này cả điểm và nhận xét của lượt INVALID không được đưa vào thống kê chính. Đây là bài học về thiết kế contract, chưa chứng minh evaluator thiếu hiểu nội dung.
