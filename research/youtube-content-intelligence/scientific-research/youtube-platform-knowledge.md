# Sự thật nền tảng YouTube

Kiểm tra 10/12/2026. Câu hỏi: phần nào là thông tin chính thức và phần nào là suy luận? Phương pháp: Help Center, API reference, revision history và claim matrix. Acceptance: ACCEPTED_WITH_LIMITATIONS cho kiến thức nền; không xác minh thuật toán phân phối.

YouTube mô tả recommendation từ nhiều tín hiệu theo ngữ cảnh; Home và video kế tiếp không hoàn toàn giống nhau. Không có trọng số đầy đủ để tái tạo. [Nguồn chính thức](https://support.google.com/youtube/answer/16089387?hl=en).

CTR đo trên impressions được tính; không bằng tổng views/impressions. Audience mix, nguồn traffic và nội dung cạnh tranh ảnh hưởng việc so sánh. Dải CTR trong Help không phải gate chung cho mọi kênh. [CTR FAQ](https://support.google.com/youtube/answer/7628154?hl=en).

Native A/B hiện hỗ trợ title, thumbnail hoặc cả hai, tối đa ba biến thể, winner theo watch time; có thể inconclusive. Đây là thử nghiệm khi nội dung tiếp xúc người xem. [A/B testing](https://support.google.com/youtube/answer/16391400?hl=en).

Retention owner Analytics là quan sát hành vi, không xác định nguyên nhân. Rewatch có thể làm audienceWatchRatio vượt 1; không ép đường cong thành survival probability. [Metrics](https://developers.google.com/youtube/analytics/metrics).

## Thay đổi phải version hóa

- Shorts public views đổi 31/03/2025; mostPopular đổi phạm vi tháng 7/2025.
- Granular quota từ 01/06/2026; videos.batchGetStats từ 03/06/2026.
- Public views theo first-frame playback từ 27/08/2026; co-views từ 16/11/2026.
- Reporting reach reports có impressions/CTR từ 15/01/2026; không tự thêm tên metric bulk vào Analytics query.

Nguồn: [Data revision](https://developers.google.com/youtube/data/revision_history), [Analytics/Reporting revision](https://developers.google.com/youtube/analytics/revision_history). Cần lưu definition_version, format và observed_at; thay đổi định nghĩa không tự là tăng trưởng nội dung.

## Giới hạn, open questions, quyết định

Không thấy toàn bộ candidate pool, ranking weights, private metrics đối thủ hoặc counterfactual distribution. Các nghiên cứu 2016/2019 chỉ là ảnh chụp lịch sử. Không suy ra sensitive attributes. Kiểm tra lại nguồn và Cloud quota trước triển khai. Claims UNKNOWN/UNSUPPORTED không được biến thành bằng chứng chắc chắn cho score.
