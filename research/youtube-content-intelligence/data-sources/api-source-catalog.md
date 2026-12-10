# API và nguồn dữ liệu

Ngày 10/12/2026. Câu hỏi: nguồn nào trả dữ liệu gì, cho ai? Phương pháp: đọc reference, auth guide, revision history và provider pages. Chi tiết endpoint ở api-capability-matrix.csv. Tất cả là DOCUMENTATION_ONLY, chưa thực hiện authenticated request.

## Kết quả chính

Data API cung cấp public metadata/counters bằng API key; owner/private parts cần OAuth. `reports.query` chỉ với authorization; retention cần một video và dimension `elapsedVideoTimeRatio`. Metric là `audienceWatchRatio`, `relativeRetentionPerformance`, `startedWatching`, `stoppedWatching`, `totalSegmentImpressions` theo report tương thích. [Auth](https://developers.google.com/youtube/data/guides/authentication), [Analytics](https://developers.google.com/youtube/analytics/channel_reports).

Reporting API có `channel_reach_basic_a1` và `channel_reach_combined_a1`: `video_thumbnail_impressions`, `video_thumbnail_impressions_ctr`. Không khai báo chúng thành camelCase metrics của Analytics query. Reporting gồm report types → tạo job → list reports → lấy download URL. [Reach reports](https://developers.google.com/youtube/reporting/v1/reports/channel_reports).

Endpoint mới `videos.batchGetStats`: 50 IDs/request; current counters; omit ID thiếu/private; duration dạng giây như `3.5s`, khác ISO8601 của `videos.list`. Không có lịch sử retroactive. [Reference](https://developers.google.com/youtube/data/reference/rest/v3/videos/batchGetStats).

`videoTrainability.get` không cần key và không dùng quota units. Nó trả lựa chọn trainability của rights holders; không cấp blanket quyền tải video, suy luận metadata, inference hoặc redistribution. Public posts đang pilot cho approved projects theo revision history; chưa đưa vào MVP. [Trainability](https://developers.google.com/youtube/data/video-trainability), [Revision](https://developers.google.com/youtube/data/revision_history).

## Trends, Studio và researcher access

Google Trends API hiện vẫn alpha/application. Landing nói window5years; announcement cụ thể1800days, relative interest được scale nhất quán giữa request. Không tìm thấy xác nhận public cho YouTube Search property, rising/related endpoints: UNKNOWN, không dựng adapter giả. UI Trends có dữ liệu sampled/normalized; số0 có thể vì low volume/noise. [API](https://developers.google.com/search/apis/trends), [Announcement](https://developers.google.com/search/blog/2025/07/trends-api), [FAQ](https://support.google.com/trends/answer/4365533?hl=en).

Studio hữu ích cho returning viewers và native A/B title-thumbnail; không coi mọi UI metric có API. Researcher Program yêu cầu affiliation cơ sở giáo dục đại học được công nhận, mục tiêu công bố nghiên cứu và điều kiện không bán research; không là đường mặc định cho creator SaaS. [Policies](https://research.youtube/policies/).

## Nguồn thay thế hợp lệ

- First-party survey/panel: consent, không suy sensitive attributes, giữ mục đích và expiry; chưa có participant.
- RSS/news/search API: quyền headline/snippet/full text khác nhau; RSS không tự cấp quyền LLM training. Chỉ dùng trích dẫn ngắn và link khi phù hợp license; không có public Google News API nào được xác minh trong phiên.
- Reddit: commercial access cần agreement; model training cần quyền rights holders. Không thu thập comments để lách YouTube. [Terms](https://redditinc.com/policies/data-api-terms).
- Open research datasets: kiểm tra license từng version; public download không đủ chứng minh quyền AI/commercial; tránh video media/transcript không có chain of rights.
- Google Ads Keyword Planner: official programmatic service nhưng Search ads demand khác YouTube audience demand.

## Giới hạn, open questions, quyết định

Chưa có key/token, Cloud quota thực tế, Alpha access, vendor contract, DPA hoặc panel. Auth section của Analytics query có yêu cầu youtube.readonly bên cạnh bảng scopes analytics; phải xác minh minimal scope bằng smoke test ở giai đoạn được quyền. ACCEPTED_WITH_LIMITATIONS cho discovery; acquisition thực tế BLOCKED ở phần cần credentials/approval.
