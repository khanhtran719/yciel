# Ước lượng chi phí — kịch bản kế hoạch, không báo giá

Không có invoice, token telemetry hoặc provider purchase trong phiên này. USD dùng để so sánh; không quy đổi VND bằng tỷ giá chưa xác minh. Human rates, model rates và token counts dưới là **giả định budget**; phải thay bằng quote/runtime thật trước quyết đầu tư. API quota không đồng nghĩa phí trả tiền/quota mua được.

Công thức model: C=(Tin/1e6×Pin + Tout/1e6×Pout)×passes/retries. Scenario Pin=$3/M input, Pout=$15/M output; không đại diện model/vendor cụ thể.

| Mode | Tokens tổng/review giả định | Model cost/review | 100 review/month |
|---|---|---:|---:|
| Quick | 12k input +3k output | $0.081 | $8.10 |
| Full editorial (gồm thêm integrity/critique) | 36k +9k | $0.243 | $24.30 |
| Full evidence | 60k +12k | $0.360 | $36.00 |

Retries20%: lần lượt $9.72/$29.16/$43.20 mỗi100 reviews. Đây không là chi phí toàn hệ thống. Transcript dài/context duplication có thể x5; remote tools/long outputs/thinking có thể có billing khác chưa tính. Giá plan consumer không phải giá API.

| Hạng mục | Giả định | Ước tính |
|---|---|---:|
| Pilot implementation A | 40–80 h engineering ×$30–60/h | $1,200–4,800 |
| B incremental market adapter | 40–100 h ×$30–60/h | $1,200–6,000 + license |
| C cumulative research/data/policy/calibration | 160–400 h ×$30–60/h | $4,800–24,000 + legal/data |
| D cumulative platform research | 500–1,200 h ×$30–60/h | $15,000–72,000+; no commitment |
| Human panel pilot EXP-003 | 30scripts×3raters×0.5h×$15–40/h | $675–1,800 |
| Nhận báo cáo vận hành | 100×0.25h×$20–50/h | $500–1,250/month |
| Local storage/compute allowance | $0–30/month | planning reserve |
| Ongoing maintenance | 4–8h×$30–60/h | $120–480/month |

Research completion lao động chưa được đo; planning cho research expansion thêm40–100 h×$30–60=$1,200–6,000, không phải chi phí thực đã tiêu. Legal/vendor approval effort và timeline UNKNOWN, không gán fee chắc chắn. EXP-013 production/panel budget chưa ước đủ vì không có treatment/assets/exposure plan.

Ví dụ A 100 review/month: model retries$29.16 + human$500–1,250 + maintenance$120–480 + local$0–30 = **$649.16–1,789.16/month**, trước tax/legal/provider. Human là phần lớn; dùng multi-judge mặc định chưa chứng minh ROI. Break-even theo thời gian: tiết kiệm15phút×100×$30/h=$750/month; cần so thêm chất lượng/false positives và implementation amortization. Không có measured time saving, nên chưa có ROI xác nhận.

Provider prices hiện hành trong [comparison](../data-sources/third-party-provider-comparison.md); ví dụ Exploding Topics Business$249 + API$1,000/month ở mức thấp quan sát là $1,249/month trước commercial terms. Không dùng khoản đó như recommendation mua. Standard YouTube quota engineering estimate ở [quota](../data-sources/api-quota-cost-analysis.md); OAuth/audit/license vẫn là blocker.

Acceptance cost: phép tính kế hoạch được kiểm, đơn giá/công sức chưa được quote/đo. Owner nên đặt cap cho A trước implementation; B phải thắng ablation; C cần grant/outcomes; D NO-GO ở bằng chứng hiện tại.
