# Thiết kế benchmark dataset

**PROPOSED — chưa thu thập.** Câu hỏi: reviewer có thêm ích lợi ở kênh nhỏ và nội dung bình thường không? Compliance gate Phase 02 chưa cho phép API-derived benchmark300 video. Không tái sử dụng dataset cũ Narrative Lab cho score tới khi xác minh acquisition/license/TTL.

## Sampling frame

Pilot feasibility30 channels×10videos=300 videos; target1000–3000chỉ sau gate và power analysis. Primary population: narrative long-form Việt ở economic/business/career/personal finance/social/minidoc. Khóa format, ngôn ngữ, time range, inclusion/exclusion trước khi biết outcome. Kênh nhỏ/trung/lớn dùng definition định trước theo permitted metadata; không chọn quota theo successful channels. Khởi đầu10channels/mỗi nhóm size là quota thiết kế, không claim population representativeness.

Channel-first frame từ danh sách đã cấp phép và discovery nhiều query; liệt kê uploads trong cửa sổ đủ điều kiện rồi chọn ngẫu nhiên có seed, tối đa10/channel để giảm dominance. Khi cần strata performance cao/trung/thấp, định nghĩa từ outcome cửa sổ tuổi cố định sau sampling; nếu oversample tails thì giữ selection probabilities và báo diagnostic subset, không ước lượng population rate trực tiếp.

Bắt buộc có evergreen/trending, mới/cũ và unsuccessful content; video chưa đủ horizon giữ censored, không coi0. Cross-post/series/rewrite cùng đề tài là cluster để không leakage. Không thu raw transcript nếu chưa có rights; reference thumbnail chỉ xem/giữ theo license, không download media mặc định.

## Tables tối thiểu

Channel/frame/source/grant; video metadata snapshot; preproduction script + packaging versions; feature_cutoff; publication event; outcome snapshots7/28/90days nếu quyền đủ; production/change log; missing/censor reason; metric-definition regime; sampling probability và exclusion log. A video có outcome nhưng không có script trước publish không là dữ liệu training cho script-only prediction.

## Validation dataset khác market dataset

300publicvideos có thể giúp feasibility/cohort discovery khi được quyền, nhưng không đủ chứng minh script predictor. Cần các bản script/packaging thật trước phát hành và owner outcomes sau đó. 1000videos cùng3channels không bằng1000independent observations. Sample size cuối theo effect/variance/cluster power, không số tròn.

Acceptance: design complete; DATA_COLLECTION_BLOCKED. Open questions: sampling frame coverage, exact definition of channel size, channel/provider rights, target horizon và outcome value do owner chọn.
