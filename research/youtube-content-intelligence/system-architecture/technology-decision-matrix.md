# Lựa chọn công nghệ

| Option | Fit hiện tại | Khi chọn | Cost/maintenance và hạn chế |
|---|---|---|---|
| Giữ workflow hiện có + Markdown/JSON | Cao nhất | Research và ít reviews | Ít setup, grep/CSV đủ; manual discipline |
| Codex skills workflow | Cao, S1–S4 đã có | Coordinator kiểm toàn văn và evidence | Runtime/model drift; không tự đủ enforcement |
| Local Python CLI | Cao khi có automation lặp | Reuse Python foundation và stats tooling | Một executable nhỏ; tests policy/schema required trước adopt |
| TypeScript CLI | Khả thi nhưng chưa cần | Team TS hoặc tool protocol integration dominant | Thêm stack so Python existing; không lý do chỉ vì phổ biến |
| MCP integration | Optional adapter | Provider có official MCP và license đúng scope | Protocol không tự là quyền; provider lock-in/auth/trust boundary |
| JSON artifacts | Chọn ban đầu | 10–100 reviews/month, một writer | Diff/audit dễ; references/grants cần validator |
| SQLite | Bước tiếp hợp lý | Query lineage, transaction, growing local index | Single-writer tradeoff; không đặt file DB trên network share để multiwriter |
| DuckDB | Analytical sidecar có điều kiện | Licensed snapshots lớn, batch analysis | Không operational grant store nhiều writer; lifecycle copies cần quản |
| PostgreSQL | Defer | Shared concurrent writers, server auth/reporting | Ops/backups/migrations; không đáng cho local research |

Nguồn lựa chọn kỹ thuật: [SQLite appropriate uses](https://www.sqlite.org/whentouse.html), [DuckDB concurrency](https://duckdb.org/docs/2.0/connect/concurrency), [PostgreSQL concurrency](https://www.postgresql.org/docs/current/mvcc-intro.html). Đây là assessment theo workload giả định, không benchmark performance. Không cài dependency, chọn cloud hoặc tạo database trong nghiên cứu.

Decision ADR-01: files + current coordinator; Python wrapper only after approval. Invariant: permission gate and version references survive restarts. Reconsider khi actual concurrent writes/collaboration hoặc operator time cho manual reconciliation vượt benefit. Avoid vector DB until retrieval error/scale measured; keyword/metadata cohorts first.

Ghi chú: docs DuckDB2.0 mô tả Quack cho nhiều process và DuckLake với PostgreSQL catalog. Đề xuất chỉ chọn chế độ local đơn giản; không khẳng định DuckDB tuyệt đối không hỗ trợ nhiều process. Các lựa chọn remote đó vượt nhu cầu MVP.
