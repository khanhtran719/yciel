# SYNTHETIC FIXTURE, NOT A LIVE REVIEW

{
  "format": "yciel.review/2",
  "role": "S4",
  "packet_sha256": "279c63ec43be39f6815e3124d71ae568b07d902c3040abef636661f787204619",
  "actor_id": "fixture-reviewer",
  "execution_id": "final-S4",
  "mode": "fixture",
  "status": "COMPLETE",
  "read_scope": [
    {
      "artifact_id": "script",
      "start": 1,
      "end": 3
    },
    {
      "artifact_id": "brief",
      "start": 1,
      "end": 1
    },
    {
      "artifact_id": "content_promise",
      "start": 1,
      "end": 1
    },
    {
      "artifact_id": "title",
      "start": 1,
      "end": 1
    },
    {
      "artifact_id": "thumbnail_concept",
      "start": 1,
      "end": 1
    },
    {
      "artifact_id": "ledger",
      "start": 1,
      "end": 1
    }
  ],
  "strengths": [],
  "findings": [],
  "limitations": [
    "Predetermined fixture; no live reviewer execution."
  ],
  "disposition": "Đối soát tại NarrativeLab; fixture không cấp gate.",
  "audit_scope": "Dòng tiền thuần và title mới theo ledger mô phỏng.",
  "uninspected": [
    "Kế toán thực tế, pháp lý, chất lượng truyện và thị trường."
  ],
  "claims": [
    {
      "id": "C1",
      "material": true,
      "status": "PASS",
      "label": "SIMULATION",
      "locator": {
        "artifact_id": "script",
        "sha256": "f116fb45769336c9e60a023563b11d4ab6cd4b020d7cf8bcda0eb9433c1ecee0",
        "start": 2,
        "end": 2,
        "quote": "Thu 12, chi 5, dòng tiền thuần còn 7; chưa đủ dữ kiện tính lợi nhuận."
      },
      "oracle": [
        {
          "artifact_id": "ledger",
          "sha256": "2900b2c1accb26e39d39e5cc1bb377eed4fbb84dfb5a22e42ca5f009402ededd",
          "start": 1,
          "end": 1,
          "quote": "SIMULATION: thu 12, chi 5, dòng tiền thuần 7; chưa có đủ dữ liệu tính lợi nhuận."
        }
      ],
      "reasoning": "12 - 5 = 7; phiên bản mới không khẳng định lợi nhuận là 12.",
      "dependencies": [
        "script",
        "ledger"
      ],
      "required_action": "Coordinator đối soát với finding gốc.",
      "limitations": "Chỉ fixture; không xác minh báo cáo tài chính thực."
    },
    {
      "id": "C2",
      "material": true,
      "status": "PASS",
      "label": "SIMULATION",
      "locator": {
        "artifact_id": "title",
        "sha256": "aaeffe5350fb5bf3bf5ec12315be74af402bcfed06f36cf36b4e7c8ec735b32d",
        "start": 1,
        "end": 1,
        "quote": "Thu 12, còn bao nhiêu?"
      },
      "oracle": [
        {
          "artifact_id": "ledger",
          "sha256": "2900b2c1accb26e39d39e5cc1bb377eed4fbb84dfb5a22e42ca5f009402ededd",
          "start": 1,
          "end": 1,
          "quote": "SIMULATION: thu 12, chi 5, dòng tiền thuần 7; chưa có đủ dữ liệu tính lợi nhuận."
        }
      ],
      "reasoning": "12 - 5 = 7; phiên bản mới không khẳng định lợi nhuận là 12.",
      "dependencies": [
        "title",
        "ledger"
      ],
      "required_action": "Coordinator đối soát với finding gốc.",
      "limitations": "Chỉ fixture; không xác minh báo cáo tài chính thực."
    }
  ],
  "coverage": {
    "integrity": {
      "status": "ASSESSED",
      "rationale": "Hai claim theo audit_scope.",
      "evidence": [
        {
          "artifact_id": "script",
          "sha256": "f116fb45769336c9e60a023563b11d4ab6cd4b020d7cf8bcda0eb9433c1ecee0",
          "start": 2,
          "end": 2,
          "quote": "Thu 12, chi 5, dòng tiền thuần còn 7; chưa đủ dữ kiện tính lợi nhuận."
        },
        {
          "artifact_id": "ledger",
          "sha256": "2900b2c1accb26e39d39e5cc1bb377eed4fbb84dfb5a22e42ca5f009402ededd",
          "start": 1,
          "end": 1,
          "quote": "SIMULATION: thu 12, chi 5, dòng tiền thuần 7; chưa có đủ dữ liệu tính lợi nhuận."
        }
      ],
      "modality": "text"
    }
  }
}
