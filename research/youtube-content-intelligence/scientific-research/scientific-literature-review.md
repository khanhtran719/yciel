# Tổng quan khoa học

Ngày chốt: 10/12/2026. Đây là scoping review có chủ đích, không tự nhận systematic review toàn bộ literature. Có 31 tài liệu học thuật đáng xem xét; số đọc sâu được tính theo các mục FULL_SECTIONS bên dưới. Những nguồn METADATA chỉ là ứng viên, không được dùng làm bằng chứng về kết quả. Không chạy lại thí nghiệm của các bài báo.

## Câu hỏi và phương pháp

Có bằng chứng nào chuyển được từ đánh giá văn bản sang quyết định sản xuất narrative long-form tiếng Việt? Phân nhóm theo (a) popularity sau phát hành, (b) cơ chế attention/storytelling, (c) meta-evaluation judge, (d) uncertainty/validation. Đọc abstract, methods/results/limitations có thể truy cập; DOI/Crossref và trang tác giả/venue kiểm tra bibliography. Các DOI tìm kiếm sai hoặc trùng phiên bản bị loại. Không dùng số lượng nguồn thay cho sức mạnh bằng chứng.

## Kết luận có ảnh hưởng quyết định

1. Early-view forecasting là bài toán khác pre-production: L01 có views sau phát hành làm input. Không chuyển accuracy đó sang script-only.
2. Có cơ sở để thử reviewer có rubric và dẫn chiếu, nhưng L11–L17 cho thấy độ dài, thứ tự, độ khó và chuẩn human/model ảnh hưởng kết quả. Các bài này không xác minh quality score tiếng Việt hoặc khả năng đo retention.
3. Curiosity, narrative transportation, arousal tạo giả thuyết hữu ích; không phải công thức nhân quả cho CTR hoặc views. L06–L08 mới được xác minh bibliography, cần đọc thêm trước khi dùng làm nền định lượng.
4. Leakage và shift là rủi ro trung tâm. Validation phải theo thời gian, nhóm kênh và feature cutoff. Confidence phát biểu bởi LLM chưa phải xác suất.
5. Không tìm được trong tập nguồn đã thẩm định một mô hình script-only được kiểm chứng prospective cho narrative tiếng Việt. Đây là giới hạn bằng chứng của review, không phải chứng minh mô hình như vậy không thể tồn tại.

## Nghiên cứu đã sàng lọc

### L01 — Predicting the popularity of online content

[Szabo, Gabor; Huberman, Bernardo A.; 2008/11/04](https://arxiv.org/abs/0811.0405). Mức đọc: **FULL_SECTIONS**. Sức mạnh: MODERATE_DOMAIN_LIMITED.

- Câu hỏi: Dự báo popularity cần dữ liệu gì?
- Dataset: 7.146 video từ danh sách recently-added năm 2008; chuỗi views hằng ngày; Digg
- Phương pháp: Mô hình tăng trưởng và hồi quy log từ early attention
- Phát hiện: Early views có tín hiệu dự báo; YouTube cần lịch sử dài hơn Digg trong nghiên cứu
- Giới hạn: Dữ liệu rất cũ; dự báo sau phát hành; phân phối hiện nay khác
- Áp dụng: Bắt buộc ghi prediction cutoff; không dùng làm chứng cứ script-only
- Tái lập: Có phương pháp full text; chưa tái chạy dữ liệu gốc

### L02 — Using early view patterns to predict the popularity of youtube videos

[Henrique Pinto; Jussara M. Almeida; Marcos A. Gonçalves; 2013-2-4](https://doi.org/10.1145/2433396.2433443). Mức đọc: **METADATA**. Sức mạnh: CANDIDATE_ONLY.

- Câu hỏi: View patterns sớm giúp dự báo như thế nào?
- Dataset: Chưa kiểm tra full text
- Phương pháp: Tài liệu về early-view prediction; chưa thẩm định mô hình chi tiết
- Phát hiện: Chỉ xác nhận title/author/DOI; không trích accuracy
- Giới hạn: Chưa đọc full text; không phải bằng chứng pre-release
- Áp dụng: Ứng viên mở rộng benchmark sau phát hành
- Tái lập: Chưa kiểm tra data/code

### L03 — The tube over time

[Flavio Figueiredo; Fabrício Benevenuto; Jussara M. Almeida; 2011-2-9](https://doi.org/10.1145/1935826.1935925). Mức đọc: **METADATA**. Sức mạnh: CANDIDATE_ONLY.

- Câu hỏi: Popularity tăng theo thời gian thế nào?
- Dataset: Chưa kiểm tra full text
- Phương pháp: Characterization; chi tiết chưa thẩm định
- Phát hiện: Xác minh DOI của nghiên cứu The tube over time
- Giới hạn: Không suy ra cơ chế recommendation hiện tại
- Áp dụng: Nguồn nền cho video-age bias
- Tái lập: Chưa kiểm tra data/code

### L04 — Deep Neural Networks for YouTube Recommendations

[Paul Covington; Jay Adams; Emre Sargin; 2016](https://research.google/pubs/deep-neural-networks-for-youtube-recommendations/). Mức đọc: **ABSTRACT**. Sức mạnh: MODERATE_HISTORICAL.

- Câu hỏi: Hệ đề xuất lớn được tổ chức thế nào?
- Dataset: Dữ liệu nội bộ YouTube; không truy cập
- Phương pháp: Candidate generation và ranking neural networks
- Phát hiện: Mô tả hệ thống hai giai đoạn năm 2016
- Giới hạn: Lịch sử; không phải thuật toán 2026 hay công thức cho creator
- Áp dụng: Phân biệt phân phối và chất lượng văn bản
- Tái lập: Dữ liệu hệ thống đóng

### L05 — Recommending What Video to Watch Next: A Multitask Ranking System

[Aditee Ajit Kumthekar; Aniruddh Nath; Ed H. Chi; Jilin Chen; Li Wei; Lichan Hong; Mahesh Sathiamoorthy; Shawn Andrews; Xinyang Yi; Zhe Zhao; 2019](https://research.google/pubs/recommending-what-video-to-watch-next-a-multitask-ranking-system/). Mức đọc: **ABSTRACT**. Sức mạnh: MODERATE_HISTORICAL.

- Câu hỏi: Ranking nhiều mục tiêu và selection bias?
- Dataset: Dữ liệu hệ thống công nghiệp; không truy cập
- Phương pháp: Multitask learning; mixture-of-experts; xử lý selection bias
- Phát hiện: Nhiều mục tiêu và bias cùng ảnh hưởng ranking
- Giới hạn: Không cung cấp trọng số hiện hành; không chuyển thành viral score
- Áp dụng: Không tối ưu một metric duy nhất
- Tái lập: Dữ liệu đóng; chưa tái lập

### L06 — The psychology of curiosity: A review and reinterpretation.

[George Loewenstein; 1994-7](https://doi.org/10.1037/0033-2909.116.1.75). Mức đọc: **METADATA**. Sức mạnh: CANDIDATE_ONLY.

- Câu hỏi: Tò mò liên hệ information gap thế nào?
- Dataset: Bài tổng quan lý thuyết; chưa đọc toàn văn
- Phương pháp: Lý thuyết information gap; chi tiết chưa thẩm định trong phiên
- Phát hiện: Xác minh bản gốc 1994; loại nhầm bản in lại 2007 khỏi đếm nguồn
- Giới hạn: Không phải thử nghiệm retention YouTube
- Áp dụng: Dùng như giả thuyết cơ chế cho hook; không cho trọng số
- Tái lập: Không kiểm tra dữ liệu gốc

### L07 — The role of transportation in the persuasiveness of public narratives.

[Melanie C. Green; Timothy C. Brock; 2000-11](https://doi.org/10.1037/0022-3514.79.5.701). Mức đọc: **METADATA**. Sức mạnh: CANDIDATE_ONLY.

- Câu hỏi: Narrative transportation và thuyết phục?
- Dataset: Chưa đọc toàn văn
- Phương pháp: Nghiên cứu tâm lý về transportation
- Phát hiện: Chỉ xác minh nguồn gốc; không báo effect size
- Giới hạn: Thuyết phục không tương đương watch time
- Áp dụng: Ứng viên cho coherence/emotional involvement
- Tái lập: Chưa kiểm tra data/code

### L08 — The Extended Transportation-Imagery Model: A Meta-Analysis of the Antecedents and Consequences of Consumers' Narrative Transportation

[Tom van Laer; Ko de Ruyter; Luca M. Visconti; Martin Wetzels; 2014-2-1](https://doi.org/10.1086/673383). Mức đọc: **METADATA**. Sức mạnh: CANDIDATE_ONLY.

- Câu hỏi: Tổng hợp bằng chứng transportation?
- Dataset: Meta-analysis; chưa kiểm tra tập nghiên cứu thành phần
- Phương pháp: Meta-analysis theo metadata
- Phát hiện: Xác minh tài liệu; chưa dùng con số kết quả
- Giới hạn: Chuyển miền sang tiếng Việt/YouTube chưa rõ
- Áp dụng: Nguồn cần đọc thêm khi hiệu chỉnh rubric
- Tái lập: Chưa kiểm tra tài liệu bổ sung

### L09 — What Makes Online Content Viral?

[Jonah Berger; Katherine L. Milkman; 2012-4](https://doi.org/10.1509/jmr.10.0353). Mức đọc: **ABSTRACT**. Sức mạnh: MODERATE_DOMAIN_LIMITED.

- Câu hỏi: Cảm xúc liên hệ chia sẻ thế nào?
- Dataset: Bài New York Times trong ba tháng và thí nghiệm báo cáo trong abstract
- Phương pháp: Quan sát có control và thực nghiệm cảm xúc
- Phát hiện: Arousal có liên hệ với chia sẻ; valence đơn thuần không đủ
- Giới hạn: Email sharing báo chí khác YouTube; không suy ra tác động riêng của drama
- Áp dụng: Đánh giá động lực share như giả thuyết, không dự báo tỷ lệ
- Tái lập: DOI/abstract xác minh; chưa tái lập

### L10 — States of curiosity modulate hippocampus-dependent learning via the dopaminergic circuit

[Matthias J Gruber; Bernard D Gelman; Charan Ranganath; 2014 Oct 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4252494/). Mức đọc: **FULL_SECTIONS**. Sức mạnh: MODERATE_DOMAIN_LIMITED.

- Câu hỏi: Tò mò liên hệ ghi nhớ như thế nào?
- Dataset: Nhiệm vụ trivia và incidental faces; fMRI, kiểm tra nhớ ngay và trễ
- Phương pháp: So sánh mức curiosity; ROI brain activity; kiểm tra nhớ
- Phát hiện: Curiosity đi cùng cải thiện ghi nhớ trong thiết kế nghiên cứu
- Giới hạn: Nhóm nhỏ trong phòng lab; không đo CTR hay retention video
- Áp dụng: Cơ chế hook cần payoff có ý nghĩa; không chấm neuroscience score
- Tái lập: Full text có methods; chưa tái chạy

### L11 — Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena

[Zheng, Lianmin; Chiang, Wei-Lin; Sheng, Ying; Zhuang, Siyuan; Wu, Zhanghao; Zhuang, Yonghao; Lin, Zi; Li, Zhuohan; Li, Dacheng; Xing, Eric P.; Zhang, Hao; Gonzalez, Joseph E.; Stoica, Ion; 2023/06/09](https://arxiv.org/abs/2306.05685). Mức đọc: **FULL_SECTIONS**. Sức mạnh: STRONG_WITHIN_BENCHMARK.

- Câu hỏi: LLM judge đồng thuận với người đến đâu?
- Dataset: 80 câu MT-Bench; 58 labelers; khoảng 3.000 expert votes; Arena
- Phương pháp: Pairwise và single rating; phân tích tie và bias
- Phát hiện: Đồng thuận cao ở một số thiết lập; hơn 80% không áp dụng mọi định nghĩa tie
- Giới hạn: Văn bản chatbot; labeler chọn lọc; bias vị trí/độ dài/tự ưu ái
- Áp dụng: So sánh judge và human độc lập; báo tie coverage
- Tái lập: Code/data công khai theo paper; chưa chạy

### L12 — G-Eval: NLG Evaluation using GPT-4 with Better Human Alignment

[Liu, Yang; Iter, Dan; Xu, Yichong; Wang, Shuohang; Xu, Ruochen; Zhu, Chenguang; 2023/03/29](https://arxiv.org/abs/2303.16634). Mức đọc: **FULL_SECTIONS**. Sức mạnh: MODERATE_DOMAIN_LIMITED.

- Câu hỏi: Rubric/form filling cải thiện human alignment?
- Dataset: SummEval, Topical-Chat, QAGS
- Phương pháp: LLM evaluation theo tiêu chí; đối chiếu correlation với human
- Phát hiện: Spearman 0,514 ở summarization được báo cáo; còn thiên lệch văn bản LLM
- Giới hạn: Không phải script/video; correlation không phải accuracy
- Áp dụng: Rubric tách chiều, factuality riêng; không lấy 0,514 làm kỳ vọng YCIEL
- Tái lập: Code được công bố; chưa chạy

### L13 — Large Language Models are not Fair Evaluators

[Wang, Peiyi; Li, Lei; Chen, Liang; Cai, Zefan; Zhu, Dawei; Lin, Binghuai; Cao, Yunbo; Liu, Qi; Liu, Tianyu; Sui, Zhifang; 2023/05/29](https://arxiv.org/abs/2305.17926). Mức đọc: **FULL_SECTIONS**. Sức mạnh: STRONG_WITHIN_BENCHMARK.

- Câu hỏi: Đổi thứ tự đáp án làm lệch judge?
- Dataset: Vicuna benchmark 80 prompts; human annotation theo paper
- Phương pháp: Đảo vị trí; balanced position calibration; human fallback
- Phát hiện: Thứ tự có thể thay đổi kết luận đáng kể
- Giới hạn: Model/prompt cũ; hiệu ứng phải đo lại trên nội dung Việt
- Áp dụng: AB/BA randomization; tie/abstain; không majority vote mù
- Tái lập: Code/annotation công bố; chưa chạy

### L14 — Length-Controlled AlpacaEval: A Simple Way to Debias Automatic Evaluators

[Dubois, Yann; Galambosi, Balázs; Liang, Percy; Hashimoto, Tatsunori B.; 2024/04/06](https://arxiv.org/abs/2404.04475). Mức đọc: **FULL_SECTIONS**. Sức mạnh: STRONG_WITHIN_BENCHMARK.

- Câu hỏi: Giảm thiên lệch ưu ái văn bản dài?
- Dataset: AlpacaEval 805 instructions và hơn 120 model theo bài
- Phương pháp: GLM điều chỉnh chênh độ dài; verbosity manipulation
- Phát hiện: Giảm gameability; tương quan rank model tăng trong benchmark
- Giới hạn: Không chứng minh nhân quả cho kịch bản; độ dài đôi khi mang thông tin thật
- Áp dụng: Length/style mutation và matched comparisons
- Tái lập: Code công khai; chưa chạy

### L15 — RewardBench: Evaluating Reward Models for Language Modeling

[Lambert, Nathan; Pyatkin, Valentina; Morrison, Jacob; Miranda, LJ; Lin, Bill Yuchen; Chandu, Khyathi; Dziri, Nouha; Kumar, Sachin; Zick, Tom; Choi, Yejin; Smith, Noah A.; Hajishirzi, Hannaneh; 2024/03/20](https://arxiv.org/abs/2403.13787). Mức đọc: **FULL_SECTIONS**. Sức mạnh: STRONG_WITHIN_BENCHMARK.

- Câu hỏi: Reward/judge có nhận ra lỗi xác minh được?
- Dataset: Prompt-chosen-rejected ở chat, safety, reasoning
- Phương pháp: Cặp có lý do đúng/sai; nhiều loại reward model
- Phát hiện: Hiệu năng khác nhau theo nhóm tác vụ; điểm tổng che điểm yếu
- Giới hạn: Reward ranking không đo chất lượng video; nhiều nguồn dữ liệu riêng
- Áp dụng: Tạo oracle lỗi factual/logic độc lập với nhận xét phong cách
- Tái lập: Data/code công khai; chưa chạy

### L16 — JudgeBench: A Benchmark for Evaluating LLM-based Judges

[Tan, Sijun; Zhuang, Siyuan; Montgomery, Kyle; Tang, William Y.; Cuadron, Alejandro; Wang, Chenguang; Popa, Raluca Ada; Stoica, Ion; 2024/10/16](https://arxiv.org/abs/2410.12784). Mức đọc: **FULL_SECTIONS**. Sức mạnh: STRONG_WITHIN_BENCHMARK.

- Câu hỏi: Preference alignment có đủ đo judge correctness?
- Dataset: Cặp từ bài knowledge, reasoning, math, coding có kiểm tra đúng/sai
- Phương pháp: Tạo cặp từ cùng model; đảo vị trí; oracle correctness
- Phát hiện: Nhiều judge mạnh khó phân biệt cặp khó; đồng thuận không phải ground truth
- Giới hạn: Cặp kỹ thuật khó khác thẩm mỹ narrative
- Áp dụng: Tách editorial preference khỏi kiểm chứng sự thật
- Tái lập: Data/code công khai; chưa chạy

### L17 — Prometheus 2: An Open Source Language Model Specialized in Evaluating Other Language Models

[Kim, Seungone; Suk, Juyoung; Longpre, Shayne; Lin, Bill Yuchen; Shin, Jamin; Welleck, Sean; Neubig, Graham; Lee, Moontae; Lee, Kyungjae; Seo, Minjoon; 2024/05/02](https://arxiv.org/abs/2405.01535). Mức đọc: **FULL_SECTIONS**. Sức mạnh: MODERATE_DOMAIN_LIMITED.

- Câu hỏi: Evaluator mở có hỗ trợ cả chấm và pairwise?
- Dataset: Feedback/Preference Collection; FLASK, MT-Bench, HHH, Auto-J
- Phương pháp: Huấn luyện hai định dạng, weight merging, human/model correlation
- Phát hiện: Có tiến bộ trong benchmark; bài khuyến nghị kết hợp human evaluation
- Giới hạn: Một phần chuẩn là model khác; domain/language transfer chưa đủ
- Áp dụng: Chưa cần fine-tune; chọn theo eval địa phương, không theo leaderboard
- Tái lập: Weights/data/code công bố; chưa tải/chạy

### L18 — A Survey on LLM-as-a-Judge

[Gu, Jiawei; Jiang, Xuhui; Shi, Zhichao; Tan, Hexiang; Zhai, Xuehao; Xu, Chengjin; Li, Wei; Shen, Yinghan; Ma, Shengjie; Liu, Honghao; Wang, Saizhuo; Zhang, Kun; Wang, Yuanzhuo; Gao, Wen; Ni, Lionel; Guo, Jian; 2024/11/23](https://arxiv.org/abs/2411.15594). Mức đọc: **ABSTRACT**. Sức mạnh: SECONDARY.

- Câu hỏi: LLM-as-judge có nhóm phương pháp và failure mode gì?
- Dataset: Survey, không phải thí nghiệm YCIEL
- Phương pháp: Phân loại nghiên cứu evaluation
- Phát hiện: Nguồn khám phá phương pháp và rủi ro
- Giới hạn: Survey không là bằng chứng validation độc lập
- Áp dụng: Tra cứu nền; không đếm mọi paper trích dẫn là đã đọc
- Tái lập: Tài liệu công khai; chưa thẩm định mọi tham chiếu

### L19 — On Calibration of Modern Neural Networks

[Guo, Chuan; Pleiss, Geoff; Sun, Yu; Weinberger, Kilian Q.; 2017/06/14](https://arxiv.org/abs/1706.04599). Mức đọc: **FULL_SECTIONS**. Sức mạnh: STRONG_METHOD_TRANSFER_LIMITED.

- Câu hỏi: Confidence model có phản ánh xác suất đúng?
- Dataset: Image/document classification; train-validation-test riêng
- Phương pháp: Reliability diagrams, ECE, NLL và temperature scaling
- Phát hiện: Mạng chính xác vẫn có thể miscalibrated; post-hoc calibration có ích
- Giới hạn: Confidence trong text reviewer không phải softmax classifier có label
- Áp dụng: Confidence định tính trước; calibration chỉ khi có outcome định nghĩa rõ
- Tái lập: Full methods/data chuẩn; chưa chạy

### L20 — A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification

[Angelopoulos, Anastasios N.; Bates, Stephen; 2021/07/15](https://arxiv.org/abs/2107.07511). Mức đọc: **FULL_SECTIONS**. Sức mạnh: STRONG_METHOD_TRANSFER_LIMITED.

- Câu hỏi: Tạo uncertainty set với điều kiện nào?
- Dataset: Tutorial/toy và real-data examples; không có dữ liệu YCIEL
- Phương pháp: Calibration split, nonconformity score, quantile, coverage tests
- Phát hiện: Marginal coverage cần điều kiện exchangeability; không đảm bảo từng video/subgroup
- Giới hạn: Shift theo thời gian/kênh có thể phá điều kiện; interval quá rộng vô dụng
- Áp dụng: Chỉ nghiên cứu sau baseline và temporal validation
- Tái lập: Notebook/code công bố; chưa chạy

### L21 — Leakage and the Reproducibility Crisis in ML-based Science

[Kapoor, Sayash; Narayanan, Arvind; 2022/07/14](https://arxiv.org/abs/2207.07048). Mức đọc: **FULL_SECTIONS**. Sức mạnh: STRONG_METHOD_TRANSFER_LIMITED.

- Câu hỏi: Leakage làm phóng đại predictive claims ra sao?
- Dataset: Survey 329 bài/17 lĩnh vực theo paper; case civil-war prediction
- Phương pháp: Taxonomy leakage và tái lập so với logistic regression
- Phát hiện: Các mô hình phức tạp có thể mất lợi thế khi loại leakage
- Giới hạn: Không trực tiếp nghiên cứu YouTube
- Áp dụng: Feature timestamp, split-before-fit, channel/time holdout
- Tái lập: Model info sheet; chưa tái lập

### L22 — A Guideline of Selecting and Reporting Intraclass Correlation Coefficients for Reliability Research

[Terry K Koo; Mae Y Li; 2016 Mar 31](https://pmc.ncbi.nlm.nih.gov/articles/PMC4913118/). Mức đọc: **FULL_SECTIONS**. Sức mạnh: STRONG_METHOD_TRANSFER_LIMITED.

- Câu hỏi: Chọn ICC nào cho reliability?
- Dataset: Bài hướng dẫn với ví dụ minh họa; không coi ví dụ là thử nghiệm thật
- Phương pháp: Phân biệt model, single/mean, consistency/absolute agreement
- Phát hiện: ICC cần nêu dạng và confidence interval; correlation không đủ
- Giới hạn: Hướng dẫn lâm sàng; ordinal 1–5 cần alpha ordinal là chính
- Áp dụng: Báo ICC absolute agreement như sensitivity analysis
- Tái lập: Công thức/quy trình công khai; chưa chạy

### L23 — Cross‐validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure

[David R. Roberts; Volker Bahn; Simone Ciuti; Mark S. Boyce; Jane Elith; Gurutzeta Guillera‐Arroita; Severin Hauenstein; José J. Lahoz‐Monfort; Boris Schröder; Wilfried Thuiller; David I. Warton; Brendan A. Wintle; Florian Hartig; Carsten F. Dormann; 2017-3-3](https://doi.org/10.1111/ecog.02881). Mức đọc: **ABSTRACT**. Sức mạnh: MODERATE_METHOD_TRANSFER.

- Câu hỏi: Random CV sai với dữ liệu phụ thuộc ra sao?
- Dataset: Simulations và ecological case studies theo abstract
- Phương pháp: Blocked cross-validation theo time/group
- Phát hiện: Random split có thể đánh giá quá lạc quan khi phụ thuộc
- Giới hạn: Blocking cũng thay đổi bài toán interpolation/extrapolation
- Áp dụng: Rolling temporal và leave-channel-out đúng deployment
- Tái lập: Chưa kiểm tra code/full text

### L24 — The Precision-Recall Plot Is More Informative than the ROC Plot When Evaluating Binary Classifiers on Imbalanced Datasets

[Takaya Saito; Marc Rehmsmeier; 2015-3-4](https://doi.org/10.1371/journal.pone.0118432). Mức đọc: **METADATA**. Sức mạnh: CANDIDATE_ONLY.

- Câu hỏi: Đánh giá classifier trên class imbalance?
- Dataset: Chưa đọc full text
- Phương pháp: So sánh PR và ROC theo title
- Phát hiện: Chỉ xác minh nguồn, chưa dùng định lượng kết quả
- Giới hạn: Chỉ cần nếu định nghĩa outcome nhị phân; views không tự là binary
- Áp dụng: PR-AUC cho lỗi hiếm; sensitivity/specificity và cost
- Tái lập: Chưa kiểm tra code

### L25 — RANK ANALYSIS OF INCOMPLETE BLOCK DESIGNS

[RALPH ALLAN BRADLEY; MILTON E. TERRY; 1952](https://doi.org/10.1093/biomet/39.3-4.324). Mức đọc: **METADATA**. Sức mạnh: CANDIDATE_ONLY.

- Câu hỏi: Mô hình preference đôi thành ranking?
- Dataset: Phương pháp thống kê
- Phương pháp: Bradley–Terry paired comparison
- Phát hiện: Nguồn gốc mô hình đã xác minh, chưa fit
- Giới hạn: Giả định latent strength; ties và bất bắc cầu cần xử lý
- Áp dụng: Ứng viên cho ranking; không dùng với 3 script như bằng chứng
- Tái lập: Chưa kiểm tra full text

### L26 — Bootstrap Methods: Another Look at the Jackknife

[B. Efron; 1979-1-1](https://doi.org/10.1214/aos/1176344552). Mức đọc: **ABSTRACT**. Sức mạnh: MODERATE_METHOD_TRANSFER.

- Câu hỏi: Ước lượng sampling uncertainty?
- Dataset: Ví dụ median, regression và classification trong abstract
- Phương pháp: Resampling empirical distribution
- Phát hiện: Bootstrap là phương pháp ước lượng sampling distribution
- Giới hạn: Bootstrap iid sai khi videos cùng channel phụ thuộc
- Áp dụng: Cluster bootstrap theo channel/topic và paired differences
- Tái lập: Chưa kiểm tra full text; dùng định nghĩa chuẩn khi thiết kế

### L27 — A NEW MEASURE OF RANK CORRELATION

[M. G. KENDALL; 1938-6-1](https://doi.org/10.1093/biomet/30.1-2.81). Mức đọc: **METADATA**. Sức mạnh: CANDIDATE_ONLY.

- Câu hỏi: Đo tương quan thứ hạng?
- Dataset: Phương pháp thống kê
- Phương pháp: Rank correlation
- Phát hiện: Xác minh tài liệu gốc; không dùng số kết quả
- Giới hạn: Bản gốc không tự xác nhận mọi biến thể ties
- Áp dụng: Dùng tau-b với tie khi thực thi; ghi implementation
- Tái lập: Chưa kiểm tra full text

### L28 — ROUGE: A Package for Automatic Evaluation of Summaries

[Chin-Yew Lin; 2004/7](https://aclanthology.org/W04-1013/). Mức đọc: **METADATA**. Sức mạnh: CANDIDATE_ONLY.

- Câu hỏi: Đo overlap với reference summary?
- Dataset: Summarization benchmark; chi tiết chưa đọc
- Phương pháp: N-gram/sequence overlap
- Phát hiện: Tài liệu metric xác minh; không coi similarity là chất lượng narrative
- Giới hạn: Cần reference; originality/correctness không suy ra từ overlap
- Áp dụng: Baseline phụ hoặc kiểm tra lặp, không làm score storytelling
- Tái lập: Nguồn công khai; chưa chạy

### L29 — BERTScore: Evaluating Text Generation with BERT

[Zhang, Tianyi; Kishore, Varsha; Wu, Felix; Weinberger, Kilian Q.; Artzi, Yoav; 2019/04/21](https://arxiv.org/abs/1904.09675). Mức đọc: **ABSTRACT**. Sức mạnh: MODERATE_DOMAIN_LIMITED.

- Câu hỏi: Semantic similarity cải thiện NLG evaluation?
- Dataset: Machine translation và captioning theo abstract
- Phương pháp: Contextual embeddings token matching
- Phát hiện: Báo human correlation tốt hơn các metric cổ điển trong tập thử
- Giới hạn: Similarity không chứng minh fact hay chất lượng câu chuyện
- Áp dụng: Dedupe/retrieval có điều kiện license; không thay human rubric
- Tái lập: Code công khai theo paper; chưa chạy

### L30 — SummEval: Re-evaluating Summarization Evaluation

[Fabbri, Alexander R.; Kryściński, Wojciech; McCann, Bryan; Xiong, Caiming; Socher, Richard; Radev, Dragomir; 2020/07/24](https://arxiv.org/abs/2007.12626). Mức đọc: **ABSTRACT**. Sức mạnh: MODERATE_DOMAIN_LIMITED.

- Câu hỏi: NLG metric nên được meta-evaluate thế nào?
- Dataset: Summaries và human ratings từ CNN/DailyMail
- Phương pháp: So sánh nhiều automatic metrics và human assessments
- Phát hiện: Cung cấp benchmark nhiều chiều cho evaluation
- Giới hạn: Summarization tiếng Anh khác narrative Việt
- Áp dụng: Mẫu thiết kế human rubric và assessor calibration
- Tái lập: Nguồn data/code theo paper; chưa chạy

### L31 — Asking and Answering Questions to Evaluate the Factual Consistency of Summaries

[Wang, Alex; Cho, Kyunghyun; Lewis, Mike; 2020/04/08](https://arxiv.org/abs/2004.04228). Mức đọc: **ABSTRACT**. Sức mạnh: MODERATE_DOMAIN_LIMITED.

- Câu hỏi: Phát hiện factual inconsistency của summary?
- Dataset: CNN/DailyMail và XSum theo paper
- Phương pháp: Question answering đối chiếu summary và source
- Phát hiện: QAGS là cách đánh giá consistency bằng nguồn
- Giới hạn: QA model cũng có lỗi; không xác minh sự thật bên ngoài source
- Áp dụng: Evidence checks riêng, conflict resolution với nguồn gốc
- Tái lập: Code theo paper; chưa chạy

## Giới hạn và open questions

Coverage bị giới hạn bởi lỗi web-search, nguồn trả 429/520, và việc chưa có outcome/người nghe của Narrative Lab (ba script v2 đã đọc trong case study). Các paper cổ là phương pháp nền chứ không mô tả đầy đủ YouTube năm 2026. Kids/Shorts không được hưởng validation của long-form; chưa có controlled thumbnail/title study đủ sát thị trường Việt trong tập đã đọc. Cần mở rộng bằng licensed full text, hội đồng human Việt và phép thử prospective.

## Quyết định và acceptance

ACCEPTED_WITH_LIMITATIONS cho nền nghiên cứu và thiết kế review; NOT VALIDATED cho dự báo. Đi tiếp Phase 01. Không dùng một ngưỡng phổ quát từ các benchmark chatbot làm production gate.
