# FIXTURE S4

Không có reviewer/model thực thi. Đây là nội dung minh họa định trước.

{
  "format": "yciel.review/1",
  "role": "S4",
  "packet_sha256": "1887856ab21f92003e74b7ed92df6be865262fe18fd928c78e61d9799ec6e86a",
  "actor_id": "synthetic-fixture-generator",
  "execution_id": "demo-02-s4",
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
  "strengths": [],
  "findings": [],
  "limitations": [
    "Fixture được viết sẵn để kiểm transport; không có critic/auditor/model thực thi."
  ],
  "disposition": "Giữ tờ hẹn, sửa logic trả tiền theo timeline rồi kiểm lại bản mới.",
  "audit_scope": "Chỉ chronology khoản thu/chi trong oracle mô phỏng.",
  "uninspected": [
    "Nguồn thực tế, luật, tính khả thi kinh doanh, quyền quyết định ngoài cảnh này."
  ],
  "claims": [
    {
      "id": "C1",
      "material": true,
      "status": "FAIL",
      "label": "SIMULATION",
      "locator": {
        "artifact_id": "script",
        "sha256": "703864c6a9f738e78852739c88394f3bf4677eefbb3047d71286b605dab82cd7",
        "start": 4,
        "end": 4,
        "quote": "Khách sẽ trả 18 triệu lúc 17 giờ, nên bạn bảo đã đủ tiền thanh toán đúng 9 giờ."
      },
      "oracle": [
        {
          "artifact_id": "oracle",
          "sha256": "52e24c965229fb1bb676c77496e029da9ec4a5f312e89871a9fd477a721debcb",
          "start": 2,
          "end": 5,
          "quote": "Tại 09:00 thiếu 2 triệu vì 10 - 12 = -2; khoản thu 17:00 không có sẵn lúc 09:00."
        }
      ],
      "reasoning": "Tại 09:00, 10 - 12 = -2 triệu; 18 triệu đến lúc 17:00 không trả được nghĩa vụ sáng.",
      "dependencies": [
        "script",
        "oracle"
      ],
      "required_action": "Sửa hoặc bỏ claim đã đủ tiền lúc 9 giờ; không bịa khoản vay để lấp thiếu hụt.",
      "limitations": "Chỉ đối chiếu fixture định trước; không kiểm kế toán/pháp lý thực."
    }
  ]
}
