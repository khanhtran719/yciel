# FIXTURE S3

Không có reviewer/model thực thi. Đây là nội dung minh họa định trước.

{
  "format": "yciel.review/1",
  "role": "S3",
  "packet_sha256": "1887856ab21f92003e74b7ed92df6be865262fe18fd928c78e61d9799ec6e86a",
  "actor_id": "synthetic-fixture-generator",
  "execution_id": "demo-02-s3",
  "mode": "fixture",
  "status": "COMPLETE",
  "read_scope": [
    {
      "artifact_id": "script",
      "start": 1,
      "end": 5
    },
    {
      "artifact_id": "brief",
      "start": 1,
      "end": 2
    },
    {
      "artifact_id": "oracle",
      "start": 1,
      "end": 5
    }
  ],
  "strengths": [
    {
      "summary": "Giữ tờ hẹn ở câu kết: vật thể gắn với nghĩa vụ còn mở.",
      "evidence": [
        {
          "artifact_id": "script",
          "sha256": "703864c6a9f738e78852739c88394f3bf4677eefbb3047d71286b605dab82cd7",
          "start": 5,
          "end": 5,
          "quote": "Cửa hàng mở, nhưng tờ hẹn vẫn nằm trước mặt."
        }
      ]
    }
  ],
  "findings": [
    {
      "id": "F1",
      "severity": "Major",
      "confirmed": true,
      "material_hold": false,
      "affected": [
        "script"
      ],
      "locator": {
        "artifact_id": "script",
        "sha256": "703864c6a9f738e78852739c88394f3bf4677eefbb3047d71286b605dab82cd7",
        "start": 4,
        "end": 4,
        "quote": "Khách sẽ trả 18 triệu lúc 17 giờ, nên bạn bảo đã đủ tiền thanh toán đúng 9 giờ."
      },
      "summary": "Sự tự tin trả đúng 9 giờ không được chuỗi sự kiện hỗ trợ.",
      "impact": "Người đọc nhận một cơ chế phục hồi tiền không hợp lý.",
      "proposed_change": "Cho nhân vật nhận ra thiếu 2 triệu và xử lý nghĩa vụ trong phạm vi brief.",
      "verification": "Đọc lại causal bridge và đối chiếu từng mốc thu/chi.",
      "limitation": "Nhận định viết sẵn cho fixture; không là audience evidence."
    }
  ],
  "limitations": [
    "Fixture được viết sẵn để kiểm transport; không có critic/auditor/model thực thi."
  ],
  "disposition": "Giữ tờ hẹn, sửa logic trả tiền theo timeline rồi kiểm lại bản mới.",
  "full_read": true,
  "brief_assessment": "Fixture: vật thể tờ hẹn giữ mạch cảnh; cầu nối tiền cần sửa.",
  "promise": {
    "status": "NOT_RUN",
    "rationale": "Chưa kiểm packaging; không suy audience outcome.",
    "evidence": []
  }
}
