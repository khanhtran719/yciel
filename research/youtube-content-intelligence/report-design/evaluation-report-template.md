# Phase 09 — Template báo cáo đánh giá

Status của template: DESIGN; evidence/report kết quả phải lấy từ input thật. Dùng [JSON Schema](evaluation-result.schema.json), định nghĩa request, evidence, dimension, issue, permission, decision, validation. Schema0.1 không nhận predictive claims; phiên bản sau chỉ mở khi validation/grant đủ. [Ví dụ thật phạm vi đọc](example-evaluation-report.md) đi kèm JSON.

## A. Executive summary

Script/title/category/audience (observed hay hypothesis); mode; artifact+hash; review/rubric/model version thực; read scope; reviewer identity/independence; evidence status; recommendation; strengths; weaknesses. Ghi những gì còn thiếu.

## B. Market evidence

Cửa sổ, query/frame/sampling, nguồn/grant, relevant examples và raw permitted metrics với ngày/đơn vị/definition. Findings, counterevidence, coverage và limitations. Chưa có quyền/evidence → null, không ví dụ thị trường giả.

## C. Scorecard

Một hàng mỗi dimension: score hoặc N/A, scale, interpretation, confidence factors, evidence refs, rationale, counterargument, priority, missing evidence. Không total tùy ý. S3 giữ contract không total score.

## D. Section review

Hook/setup/conflict/development/turning point/climax/payoff/ending theo chức năng trong genre; không ép tất cả hiện hữu. Exact source lines/hash, function, viewer hypothesis, risk, recommended change/verification. Hypothesis chưa là audience result.

## E. Retention risk map

Qualitative locator map; model-estimated và observed retention phải là loại tách biệt với provenance/model validation/quyền. Trong v0.1 chỉ qualitative; không đường phần trăm. Thiếu dữ liệu giữ null.

## F. Competitive differentiation

Corpus/search scope, similarity/originality concerns có locator, content gaps và alternative angles nếu có evidence. Chưa search đủ → INSUFFICIENT_EVIDENCE. Không gọi ba truyện khác nhau là khác biệt toàn thị trường.

## G. Production decision

READY_FOR_PRODUCTION / REVISE_AND_REVIEW / RESEARCH_MORE / INSUFFICIENT_EVIDENCE / REJECT_WITH_REASON. Human status riêng, không machine score thay approval.

## H. Improvement roadmap

Issue/evidence/severity/section/change/expected mechanism/validation; giữ strengths và counterevidence. Không hứa uplift views/CTR. Chỉ recommendation, không rewrite.

## I. Machine-readable evidence

JSON theo schema, cross-reference validator, permission+lineage kiểm riêng. Schema parse không xác minh claim, actor độc lập, quyền hợp pháp hay predictive validity. Acceptance: cấu trúc+example được kiểm riêng trong receipt; semantic authority vẫn human/oracles.
