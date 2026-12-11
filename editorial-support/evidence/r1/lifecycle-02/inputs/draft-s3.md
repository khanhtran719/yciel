# SYNTHETIC FIXTURE, NOT A LIVE REVIEW

{
  "format": "yciel.review/2",
  "role": "S3",
  "packet_sha256": "d4a2b37b7dd524dfdadd160b701ca56074a0b59c663f7e29960fe53d9ba4ae2c",
  "actor_id": "fixture-reviewer",
  "execution_id": "draft-S3",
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
  "strengths": [
    {
      "summary": "Giữ tờ hẹn: kết thúc nối với nghĩa vụ còn mở.",
      "evidence": [
        {
          "artifact_id": "script",
          "sha256": "3313aa6b4f3b98236bb5ac4299d060f06cdbbb1eb28a3225720a3ebab8df8d7d",
          "start": 3,
          "end": 3,
          "quote": "Tờ hẹn vẫn nằm trước mặt."
        }
      ]
    }
  ],
  "findings": [
    {
      "id": "F1",
      "category": "economic_storytelling",
      "severity": "Major",
      "confirmed": true,
      "material_hold": true,
      "affected": [
        "script",
        "title"
      ],
      "locator": {
        "artifact_id": "script",
        "sha256": "3313aa6b4f3b98236bb5ac4299d060f06cdbbb1eb28a3225720a3ebab8df8d7d",
        "start": 2,
        "end": 2,
        "quote": "Thu 12, chi 5, nên lợi nhuận là 12."
      },
      "summary": "Đồng nhất tiền thu với lợi nhuận.",
      "reasoning": "Thu 12 không có nghĩa lãi 12 khi có chi 5 và chưa có đầy đủ chi phí.",
      "impact": "Cơ chế kinh tế và lời hứa title gây hiểu sai.",
      "proposed_change": "Nêu dòng tiền thuần 7 và giới hạn dữ liệu; sửa title.",
      "verification": "S4 đối chiếu script/title mới với ledger.",
      "limitation": "Finding dựng sẵn; không chứng minh reviewer tự phát hiện."
    }
  ],
  "limitations": [
    "Predetermined fixture; no live reviewer execution."
  ],
  "disposition": "Đối soát tại NarrativeLab; fixture không cấp gate.",
  "full_read": true,
  "brief_assessment": "Cần sửa phân biệt tiền thu và lợi nhuận để đáp ứng brief.",
  "coverage": {
    "narrative": {
      "status": "ASSESSED",
      "rationale": "Fixture đối chiếu cơ chế tiền và lời hứa; chưa có audience evidence.",
      "evidence": [
        {
          "artifact_id": "script",
          "sha256": "3313aa6b4f3b98236bb5ac4299d060f06cdbbb1eb28a3225720a3ebab8df8d7d",
          "start": 2,
          "end": 2,
          "quote": "Thu 12, chi 5, nên lợi nhuận là 12."
        }
      ],
      "modality": "text"
    },
    "economic_storytelling": {
      "status": "ASSESSED",
      "rationale": "Fixture đối chiếu cơ chế tiền và lời hứa; chưa có audience evidence.",
      "evidence": [
        {
          "artifact_id": "script",
          "sha256": "3313aa6b4f3b98236bb5ac4299d060f06cdbbb1eb28a3225720a3ebab8df8d7d",
          "start": 2,
          "end": 2,
          "quote": "Thu 12, chi 5, nên lợi nhuận là 12."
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
    },
    "character": {
      "status": "NOT_APPLICABLE",
      "rationale": "Fixture ba câu không đủ character arc.",
      "evidence": [],
      "modality": "text"
    },
    "content_promise": {
      "status": "ASSESSED",
      "rationale": "Fixture đối chiếu cơ chế tiền và lời hứa; chưa có audience evidence.",
      "evidence": [
        {
          "artifact_id": "script",
          "sha256": "3313aa6b4f3b98236bb5ac4299d060f06cdbbb1eb28a3225720a3ebab8df8d7d",
          "start": 2,
          "end": 2,
          "quote": "Thu 12, chi 5, nên lợi nhuận là 12."
        },
        {
          "artifact_id": "content_promise",
          "sha256": "86c59e000a21e8841b57379556111b7bfcd4ba19b6f4ac7a3486bb63c3f4e44e",
          "start": 1,
          "end": 1,
          "quote": "Phân biệt tiền thu và lợi nhuận qua cửa tiệm."
        }
      ],
      "modality": "text"
    },
    "pacing": {
      "status": "NOT_ASSESSED",
      "rationale": "Chưa đánh giá trong lượt này.",
      "evidence": [],
      "modality": "text"
    },
    "listening_clarity": {
      "status": "NOT_ASSESSED",
      "rationale": "Chưa đánh giá trong lượt này.",
      "evidence": [],
      "modality": "text"
    },
    "title": {
      "status": "ASSESSED",
      "rationale": "Fixture đối chiếu cơ chế tiền và lời hứa; chưa có audience evidence.",
      "evidence": [
        {
          "artifact_id": "script",
          "sha256": "3313aa6b4f3b98236bb5ac4299d060f06cdbbb1eb28a3225720a3ebab8df8d7d",
          "start": 2,
          "end": 2,
          "quote": "Thu 12, chi 5, nên lợi nhuận là 12."
        },
        {
          "artifact_id": "title",
          "sha256": "a25898fb67e9edf04333dc8ffc09606619e4b2d31819da091f5393c2282451b3",
          "start": 1,
          "end": 1,
          "quote": "Thu 12, lãi trọn 12."
        }
      ],
      "modality": "text"
    },
    "thumbnail": {
      "status": "ASSESSED",
      "rationale": "Fixture đối chiếu cơ chế tiền và lời hứa; chưa có audience evidence.",
      "evidence": [
        {
          "artifact_id": "thumbnail_concept",
          "sha256": "feabc59f58f353a017dfe0f50bdba53580c1774fa6e913fcb352139aa99e7027",
          "start": 1,
          "end": 1,
          "quote": "Concept: cửa tiệm và tờ hẹn, con số thu nằm sau nghĩa vụ phải trả."
        },
        {
          "artifact_id": "script",
          "sha256": "3313aa6b4f3b98236bb5ac4299d060f06cdbbb1eb28a3225720a3ebab8df8d7d",
          "start": 2,
          "end": 2,
          "quote": "Thu 12, chi 5, nên lợi nhuận là 12."
        }
      ],
      "modality": "concept"
    },
    "alignment": {
      "status": "ASSESSED",
      "rationale": "Fixture đối chiếu cơ chế tiền và lời hứa; chưa có audience evidence.",
      "evidence": [
        {
          "artifact_id": "script",
          "sha256": "3313aa6b4f3b98236bb5ac4299d060f06cdbbb1eb28a3225720a3ebab8df8d7d",
          "start": 2,
          "end": 2,
          "quote": "Thu 12, chi 5, nên lợi nhuận là 12."
        },
        {
          "artifact_id": "content_promise",
          "sha256": "86c59e000a21e8841b57379556111b7bfcd4ba19b6f4ac7a3486bb63c3f4e44e",
          "start": 1,
          "end": 1,
          "quote": "Phân biệt tiền thu và lợi nhuận qua cửa tiệm."
        },
        {
          "artifact_id": "title",
          "sha256": "a25898fb67e9edf04333dc8ffc09606619e4b2d31819da091f5393c2282451b3",
          "start": 1,
          "end": 1,
          "quote": "Thu 12, lãi trọn 12."
        },
        {
          "artifact_id": "thumbnail_concept",
          "sha256": "feabc59f58f353a017dfe0f50bdba53580c1774fa6e913fcb352139aa99e7027",
          "start": 1,
          "end": 1,
          "quote": "Concept: cửa tiệm và tờ hẹn, con số thu nằm sau nghĩa vụ phải trả."
        }
      ],
      "modality": "text"
    }
  }
}
