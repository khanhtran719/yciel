# Quota và chi phí API

Đọc ngày 10/12/2026. Tài liệu hiện tại: search.list bucket riêng100 calls/ngày, videos.insert100calls/ngày, các method khác10.000units/ngày; list thường1unit. videos.batchGetStats có bucket riêng10.000calls/ngày và600calls/phút. Reset daily quota lúc nửa đêm Pacific; không dùng timezone Việt để reset. Cloud project thực tế là nguồn vận hành cần kiểm tra. [Quota calculator](https://developers.google.com/youtube/data/determine_quota_cost), [Batch stats](https://developers.google.com/youtube/data/reference/rest/v3/videos/batchGetStats).

## Scenario planning — không phải usage đã chạy

Giả định30 channels,300 videos, mỗi channel cần1trang uploads, metadata50IDs/batch:

| Thao tác | Calls | Bucket |
|---|---:|---|
| channels.list cho30IDs |1|1general unit|
| playlistItems.list 30 channels |30|30general units|
| videos.list300IDs |6|6general units|
| Tổng bootstrap không search/comments |37|37general units|
| Discovery30queries,1page/query |30|30search calls riêng|
| Comments1page/video nếu được quyền |300|300general units bổ sung|
| Stats refresh300 videos bằng batch endpoint |6|6stats calls riêng|
| Stats refresh3.000videos |60|60stats calls riêng|

Nhiều page, lỗi, missing fields và retry làm tăng calls. Batch count tính ceil(N/50); không lấy kết quả search làm đảm bảo300 videos đủ strata. Không cộng Reporting API vào bảng Data API units; limits riêng chưa xác minh. Giá USD cho API access chưa được quote trong nguồn đã đọc; quota không phải hóa đơn. Chi phí thực tế gồm engineering, token, storage, human review và license. Không mua quota bằng chia nhiều project.

Acceptance: tài liệu và phép tính kiểm tra được; account-specific quota/load/freshness NOT RUN. Endpoint mới cần fixture thật cho duration format và omitted IDs trước khi dùng production.
