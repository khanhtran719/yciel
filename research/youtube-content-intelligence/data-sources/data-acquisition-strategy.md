# Chiến lược thu thập

Câu hỏi: thu đủ bằng chứng với ít quyền, quota và dữ liệu cá nhân nhất? Phương pháp: planning-only, gate theo purpose; không gọi API thật.

1. Bắt đầu bằng script, brief, title và thumbnail do chủ dự án có quyền cung cấp. Hash/version và exact section locators. Không tự download transcript/video đối thủ.
2. Đóng policy gate trước từng source × purpose × transform × recipient. Tách API metadata/counters khỏi editorial context; không đưa counters vào LLM để tạo score trong Standard mode.
3. Nếu được grant: channel-first sampling qua uploads playlist, rồi batch metadata; search chỉ để khám phá frame, không là census. Không chọn chỉ top results. Giữ deleted/missing như censored case thay vì xóa khỏi denominator.
4. Approval historical: schedule snapshots đúng hạn tuổi video (7/28/90days), timestamp, metric definition và policy version. Không suy snapshot ngày28 từ views hiện nay. Owner data ingest bằng query/reports; backfill replacement phải supersede record cũ, không cộng hai lần.
5. Comments chỉ khi cần hypothesis cụ thể và quyền sentiment/AI rõ. Không lưu author identifier nếu không cần; comment sample không đại diện toàn audience.
6. Trends mỗi request lưu query/topic ID, property, geo, timezone, window, category, scale và retrieval time. Snapshot CSV chỉ khi terms cho phép; không stitch UI series đã scale độc lập thành absolute trend.
7. Adapters retry có giới hạn/backoff; quota budget trước request; stop khi revoked, stale, permission unknown. Không quota sharding.

## Evidence và acceptance

Nguồn: API catalog, metric-permission matrix; [Developer Policies](https://developers.google.com/youtube/terms/developer-policies). Design complete; real acquisition NOT EXECUTED. Blockers: key/token, approval record, license, owner consent. Next owner: chủ dự án quyết định Mode A pilot; chỉ triển khai adapter khi phạm vi được chấp thuận.
