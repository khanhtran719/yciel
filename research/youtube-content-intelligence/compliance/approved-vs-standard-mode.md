# Standard và Approved modes

| Khả năng | Mode A Standard | Mode B Approved Analytics |
|---|---|---|
| Review original script theo rubric | Có với quyền nội dung | Có |
| Raw API metadata/counters | Có khi credentials/policies hợp lệ; tách khỏi score | Có |
| Owner native reports | OAuth/consent đúng scope | OAuth/consent đúng scope |
| Custom ratio/ranking/tagging/sentiment từ API | Tắt nếu không có grant | Chỉ phép biến đổi nằm trong accepted use case |
| Non-authorized stats history>30 days | Tắt | Tới36 months khi grant phù hợp |
| Metadata/comment text36 months | Không | Không; vẫn refresh/delete30 days |
| External LLM inference | Từng nguồn/recipient/purpose đủ quyền | Không tự unlock toàn bộ |
| Training/calibration | Chưa cấp quyền | Grant riêng/clarification; không tự bật |
| Protected attribute inference | Cấm | Cấm |

Mode là kết quả của policy resolver, không phải toggle do user chọn để bỏ qua gate. Approved record cần project, use case, grant evidence, phạm vi, effective/expiry, permitted fields/transforms/recipients và người xác nhận. Nếu một operation không covered, operation đó trở về blocked, không hạ cả report thành fabricated score.

Decision: nghiên cứu hoàn thành đủ để thiết kế; Mode B chưa có approval. Nguồn: [amendment](https://developers.google.com/youtube/terms/derived-metrics-policy), [revision](https://developers.google.com/youtube/terms/revision-history). Không gửi yêu cầu phê duyệt trong phiên.
