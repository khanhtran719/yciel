# Confidence: hồ sơ điều kiện tin cậy

Mỗi assessment lưu riêng: evidence coverage (những phần đã/không đọc), reliability nguồn, sample adequacy, judge agreement, validation status, freshness và permission. Không lấy trung bình bảy yếu tố để che một quyền bị thiếu.

- HIGH trong phạm vi kiểm: phép tính/locator có oracle trực tiếp tái kiểm; không mở rộng sang hiệu quả khán giả.
- MODERATE: toàn văn + brief + dẫn chứng và phản chứng; judgement của một reviewer. Nhận xét biên tập trong pilot tối đa mức này.
- LOW: trích đoạn, concept, proxy đơn, cohort lệch hoặc data cũ còn hợp lệ nhưng yếu.
- UNKNOWN: không có input cần; null score và lý do.

Permission không VERIFIED/USER_PROVIDED_REVIEW_ONLY đúng purpose → đóng thao tác, kể cả sources mạnh. Agreement NOT_MEASURED khi chỉ một lượt; không tự ước lượng. Validation NOT_VALIDATED cho tất cả audience-performance claims hiện tại. Không có confidence 90% từ cảm giác LLM.

Cách kiểm confidence về sau: trước nhìn human labels/outcomes, khóa confidence; đối chiếu lỗi theo level và coverage, kiểm high-confidence errors riêng. Muốn xác suất phải định nghĩa event, dùng held-out calibration, Brier/log loss + reliability diagram và subgroup checks (L19/L20). Coverage conformal là marginal dưới điều kiện, không bảo đảm từng kịch bản hoặc distribution shift.
