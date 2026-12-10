# So sánh sản phẩm creator/market intelligence

Câu hỏi: cần tự xây phần nào khi đã có công cụ? Phương pháp: xem12 sản phẩm/giải pháp bằng trang chính thức, pricing, terms và docs nếu có. Các ô yes/claimed phản ánh khả năng vendor công bố, không phải đã dùng thử hoặc xác minh chất lượng. UNKNOWN không đồng nghĩa không tồn tại.

Không xem score heuristic, outlier multiple, testimonial hoặc forecast chart là predictive validity. Trong các trang được kiểm tra chưa tìm thấy prospective evaluation cho kịch bản narrative tiếng Việt có baseline, holdout và sai số đủ để tái lập. Không kết luận toàn bộ vendor không có nghiên cứu nội bộ.

## vidIQ

[Nguồn sản phẩm](https://vidiq.com/plans/); [điều khoản/nguồn phạm vi](https://vidiq.com/terms/).

- Khả năng: Keyword/trend/outlier; title/thumbnail; script writer/AI coach
- Programmatic: MCP chính thức có trên mọi plan theo pricing; REST public API chưa xác minh
- Chi phí quan sát: Free150credits; Boost199USD/year (16.58/month equivalent); MAX468USD/year; local prices có thể khác
- Provenance/accuracy: YouTube metrics + proprietary recommendations; provenance từng signal chưa đủ; Chưa independent audit trong study.
- Phương pháp: Có mô tả outlier views so typical views; chưa có predictive validation prospective cho script Việt
- Quyền: MCP là đường tích hợp AI được quảng bá; không tự cấp quyền training/export/resale
- Lock-in: MEDIUM_HIGH; ưu tiên xuất evidence/provenance theo hợp đồng, tránh phụ thuộc score opaque.

## TubeBuddy

[Nguồn sản phẩm](https://www.tubebuddy.com/pricing/); [điều khoản/nguồn phạm vi](https://www.tubebuddy.com/terms-of-use).

- Khả năng: SEO; A/B testing; thumbnail analyzer; retention/audience tools
- Programmatic: Public programmatic API chưa xác minh; extension/dashboard không là API
- Chi phí quan sát: Pro43.20USD/year; Legend278.28USD/year tại page; business có điều kiện Enterprise
- Provenance/accuracy: YouTube-linked analytics + công cụ riêng; cần scope export; Chưa independent audit trong study.
- Phương pháp: Vendor feature claims; chưa thấy external predictive validation phù hợp trong nguồn đã đọc
- Quyền: Creator license không tự đủ cho team/business; AI downstream rights cần contract
- Lock-in: MEDIUM_HIGH; ưu tiên xuất evidence/provenance theo hợp đồng, tránh phụ thuộc score opaque.

## Social Blade

[Nguồn sản phẩm](https://socialblade.com/developers); [điều khoản/nguồn phạm vi](https://socialblade.com/info/terms).

- Khả năng: Channel history/ranks/charts
- Programmatic: Official Business REST API
- Chi phí quan sát: 100credits=50USD trong selector; bulk mức khác; credit/request mapping cần contract
- Provenance/accuracy: Vendor nói public stats; YouTube history tới3years; không private analytics; Chưa independent audit trong study.
- Phương pháp: Historical counters không chứng minh forecast accuracy; population coverage chưa audit
- Quyền: Bulk qua API/custom report; no website scraping; Developer Terms/AI grant chưa có
- Lock-in: MEDIUM; ưu tiên xuất evidence/provenance theo hợp đồng, tránh phụ thuộc score opaque.

## Viewstats

[Nguồn sản phẩm](https://www.viewstats.com/info); [điều khoản/nguồn phạm vi](https://www.viewstats.com/pricing).

- Khả năng: Outliers; competitor alerts; thumbnail/title research
- Programmatic: Public API chưa xác minh
- Chi phí quan sát: Business từ249USD/month; Pro price placeholder trong HTML, UNKNOWN
- Provenance/accuracy: YouTube data theo vendor; phương pháp/coverage chi tiết chưa kiểm; Chưa independent audit trong study.
- Phương pháp: Tuyên bố biết viral trước record là marketing; chưa thấy prospective holdout/error bounds
- Quyền: Không suy dashboard/plan cho API hoặc external AI ingestion; license chưa xác minh
- Lock-in: HIGH; ưu tiên xuất evidence/provenance theo hợp đồng, tránh phụ thuộc score opaque.

## 1of10

[Nguồn sản phẩm](https://1of10.com/); [điều khoản/nguồn phạm vi](https://1of10.com/terms-conditions).

- Khả năng: Outlier finder; title/thumbnail/idea generation
- Programmatic: Public API chưa xác minh
- Chi phí quan sát: Free60credits; Basic19USD/month hoặc180USD/year tại page
- Provenance/accuracy: YouTube API services theo terms; outlier/trends riêng; Chưa independent audit trong study.
- Phương pháp: Không có validation công khai đủ trong inspected pages; testimonials không là experiment
- Quyền: Terms hạn chế copy/distribute service; downstream inference/training license UNKNOWN
- Lock-in: HIGH; ưu tiên xuất evidence/provenance theo hợp đồng, tránh phụ thuộc score opaque.

## Exploding Topics

[Nguồn sản phẩm](https://explodingtopics.com/feature/et-api); [điều khoản/nguồn phạm vi](https://explodingtopics.com/terms).

- Khả năng: Emerging trends; seasonality/volatility; forecast
- Programmatic: Official API, Business add-on; endpoint reference cần account
- Chi phí quan sát: Business249USD/month + API1000USD/1000requests/month;5000req2000USD;25000req4000USD; commercial quote
- Provenance/accuracy: Nhiều nguồn web/social/search + ML và human curation theo vendor; Chưa independent audit trong study.
- Phương pháp: Proprietary forecast; chưa có dataset/holdout đủ kiểm accuracy ở niche Việt
- Quyền: Commercial product integration cần custom pricing; AI rights/data redistribution theo contract
- Lock-in: HIGH; ưu tiên xuất evidence/provenance theo hợp đồng, tránh phụ thuộc score opaque.

## Glimpse

[Nguồn sản phẩm](https://meetglimpse.com/google-trends-api/); [điều khoản/nguồn phạm vi](https://meetglimpse.com/terms/).

- Khả năng: Search trend research; estimated volume; data API
- Programmatic: Official vendor API; enterprise.meetglimpse.com/v1/interest và interest_enriched được tài liệu hóa
- Chi phí quan sát: API quote/access; không có giá công khai đủ xác minh
- Provenance/accuracy: Google Trends-derived signal + absolute-volume estimates theo vendor; không Google absolute truth; Chưa independent audit trong study.
- Phương pháp: Accuracy/reliability claims là vendor assertions; không phải error guarantee independent
- Quyền: Điều khoản internal business và restrictions; AI training quyền vendor về customer data không cấp quyền ngược cho client
- Lock-in: HIGH; ưu tiên xuất evidence/provenance theo hợp đồng, tránh phụ thuộc score opaque.

## Similarweb

[Nguồn sản phẩm](https://developers.similarweb.com/docs/similarweb-web-traffic-api); [điều khoản/nguồn phạm vi](https://www.similarweb.com/packages/web/).

- Khả năng: Website/app market research, search and competitor analysis
- Programmatic: Official API; V5/MCP và AI workflow support được quảng bá
- Chi phí quan sát: Subscription add-on/API-only custom quote; không lấy webplan làm API price
- Provenance/accuracy: Estimated digital traffic/market intelligence; không private YouTube CTR/retention; Chưa independent audit trong study.
- Phương pháp: Không suy site traffic thành demand của video; chưa audit coverage Việt
- Quyền: External-user product licensing riêng; AI integration support không blanket training grant
- Lock-in: HIGH; ưu tiên xuất evidence/provenance theo hợp đồng, tránh phụ thuộc score opaque.

## Google Ads Keyword Planner

[Nguồn sản phẩm](https://developers.google.com/google-ads/api/docs/keyword-planning/overview); [điều khoản/nguồn phạm vi](https://developers.google.com/google-ads/api/docs/api-policy/access-levels).

- Khả năng: Keyword ideas; historical Search demand; ad forecasts
- Programmatic: Official API có OAuth/developer token/access level
- Chi phí quan sát: Không xác minh phí use-case; account/access constraints; không tự chạy ads
- Provenance/accuracy: Google Ads Search planning/historical statistics; Chưa independent audit trong study.
- Phương pháp: Search advertising khác YouTube audience/video performance
- Quyền: Google Ads permissible use; inference/export/source terms cần kiểm đúng mục đích
- Lock-in: MEDIUM; ưu tiên xuất evidence/provenance theo hợp đồng, tránh phụ thuộc score opaque.

## YouTube Studio

[Nguồn sản phẩm](https://support.google.com/youtube/answer/16391400?hl=en); [điều khoản/nguồn phạm vi](https://developers.google.com/youtube/terms/developer-policies).

- Khả năng: Owner analytics; native concurrent title-thumbnail A/B
- Programmatic: Owner UI + Analytics/Reporting; native A/B automation endpoint chưa xác minh
- Chi phí quan sát: Không fee riêng được xác minh; owner/feature eligibility
- Provenance/accuracy: First-party analytics; real exposed audiences; Chưa independent audit trong study.
- Phương pháp: Actual randomized packaging evidence theo eligibility; không pre-release script validity
- Quyền: Owner consent/API policy; Studio access không quyền transform không giới hạn
- Lock-in: LOW_FOR_EXPORT; ưu tiên xuất evidence/provenance theo hợp đồng, tránh phụ thuộc score opaque.

## Morningfame

[Nguồn sản phẩm](https://morningfa.me/); [điều khoản/nguồn phạm vi](https://morningfa.me/).

- Khả năng: Guided keyword/SEO và channel-sized comparisons
- Programmatic: Public API chưa xác minh
- Chi phí quan sát: Giá UNKNOWN trong page đã đọc; không bịa mức cũ
- Provenance/accuracy: Channel analytics/cohort comparisons theo vendor; Chưa independent audit trong study.
- Phương pháp: Claims/testimonials không là validation; cohort method chưa đủ công khai
- Quyền: License/AI/commercial reuse chưa xác minh
- Lock-in: MEDIUM_HIGH; ưu tiên xuất evidence/provenance theo hợp đồng, tránh phụ thuộc score opaque.

## Google Trends

[Nguồn sản phẩm](https://developers.google.com/search/apis/trends); [điều khoản/nguồn phạm vi](https://support.google.com/trends/answer/4365533?hl=en).

- Khả năng: Relative topics/search trends/seasonality
- Programmatic: Official alpha application; UI không là API public
- Chi phí quan sát: Alpha pricing/quota UNKNOWN
- Provenance/accuracy: Sampled normalized Google search interest; Chưa independent audit trong study.
- Phương pháp: Không absolute demand; spikes có thể noise; YouTube-property alpha UNKNOWN
- Quyền: Source terms và alpha grant trước ingest; không dùng unofficial endpoints
- Lock-in: MEDIUM; ưu tiên xuất evidence/provenance theo hợp đồng, tránh phụ thuộc score opaque.

## Quyết định

Ưu tiên nền tảng review riêng có bằng chứng và integration với S3/S4. Khi cần market discovery, so một provider với quy trình thủ công được phép trước khi mua; vidIQ có official MCP đáng khảo sát nhưng chưa được cài/kết nối. Social Blade/API hay Glimpse không lấp được private retention. Exploding Topics API có baseline giá đáng kể, khó hợp pilot nhỏ. Studio native A/B là lựa chọn cho packaging experiments sau publish với owner.

ACCEPTED_WITH_LIMITATIONS cho benchmark12 giải pháp; không có purchase/license negotiation/live API test. Open questions: actual Vietnam coverage, error vs first-party, usage rights cho inference/training, quota và export cost. Không dùng provider để lách YouTube gate.
