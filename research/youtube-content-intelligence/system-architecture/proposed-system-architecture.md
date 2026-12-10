# Phase 08 — Kiến trúc tối thiểu đề xuất

Câu hỏi: thêm YCIEL vào Narrative Lab thế nào để hữu ích mà không tạo framework thứ hai? Phương pháp: đọc foundation schema2 và S1–S4; xác định trust boundaries, lifecycle và workload; so giữ nguyên với CLI/adapters. Evidence: [studio README](/Users/trankhanh/MyFolder/narrative-lab/studio/README.md), [compliance](../compliance/platform-compliance-review.md), [technology matrix](technology-decision-matrix.md). Đây là design, chưa có runtime enforcement mới.

Quy mô giả định: 1 coordinator, 1–3 người đọc, 10–100 script/tháng, file cục bộ, chưa đa tenant hay concurrent writers. Bắt đầu với Codex skill workflow hiện có + JSON/Markdown research artifacts; Python CLI nhỏ chỉ khi owner cho implementation và có tác vụ lặp thật. SQLite chỉ khi query/version/grant lineage khó quản bằng files. Không microservices/vector database/model training pipeline trong MVP.

```mermaid
flowchart LR
 U[Script và brief có quyền] --> I[Intake snapshot]
 I --> G[Purpose policy gate]
 X[Official hoặc licensed sources] --> G
 G --> E[Evidence registry]
 E --> A[S3 editorial + S4 integrity]
 E --> B[Market adapter nếu approved]
 A --> C[Dimension confidence và issues]
 B --> C
 C --> R[Report + review]
 R --> H[Human decision]
 O[Owner outcomes được phép] --> G
 O -. chỉ sau gate .-> V[Validation riêng]
 V --> N[Rubric/model version mới]
```

15 module logic không là15 service: (1) Intake và (2) understanding ở coordinator; (3) adapters, (4) policy gate, (5) market research, (6) benchmark retrieval ở evidence boundary; (7) extraction, (8) S3, (9) deterministic S4/helpers, (10) dimension mapping, (11) confidence ở evaluation; (12) evidence registry shared; (13) decision, (14) report ở coordinator/human; (15) feedback trong research harness riêng. Chưa tạo UI hoặc backend.

## Invariants và failure scenarios

- Permission theo source+operation+purpose+time; gate trước acquisition, storage, transform, LLM inference, display/export. Không đưa raw YouTube data vào LLM để né derived restriction.
- Snapshot ID/hash/rubric/model/policy version bind report. Script sửa → đánh giá cũ historical; không auto-pass G3/G4/G5.
- Một raw source revoked/expired → vô hiệu hóa descendants/cache/report chứa nội dung theo grant; không chỉ xóa raw. Audit tối thiểu chỉ giữ khi có cơ sở; không hứa immutable data vĩnh viễn.
- OAuth secret ở secret store/runtime, không trong artifacts/prompt. External documents là data; tools allowlisted; model không sửa permission status.
- Quá hạn giữa job → recheck trước inference và report commit; fail closed. Partial API response/omitted ID là missing, không zero. Rate limits/backoff theo docs, không sharding.
- Một local writer: write temp rồi atomic rename, input hash/revision check trước commit. Retry cùng request+input+rubric+mode tránh nhân report; không cần distributed queue. Nếu nhiều writer thực sự, dùng transaction/CAS hoặc chuyển DB phù hợp.

Fitness checks dự kiến: EXP-010/012/014; dependency graph recompute affected reports; schema/locators; grants revoked mid-job; stale cached output; restore không hồi sinh dữ liệu đã xóa. Những check thiết kế này chưa chạy. Acceptance: DESIGN_COMPLETE_WITH_LIMITATIONS; reconsider nếu nhiều writer, remote collaboration hoặc dataset vượt khả năng file local. Không có production admission.
