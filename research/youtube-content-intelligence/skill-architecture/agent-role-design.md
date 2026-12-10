# Vai trò, không dựng một hội đồng giả

11 góc nhìn trong nhiệm vụ được phân trách nhiệm: platform+API+compliance chịu nguồn/grant; market+audience chịu sampling và consent; storytelling+AI eval chịu rubric; statistician chịu estimand/power/holdout; strategist+architect chịu utility/chi phí; red team phản bác; research lead tổng hợp. Những vai trò này không tự chứng minh đã có 11 người hoặc model chạy.

Phiên nghiên cứu này: một assistant điều phối, không runtime subagent, không independent reviewer hoặc human panel. Chỉ self-review. Các skill và role docs là hướng dẫn đọc, không instance đã thực thi.

Triển khai tối thiểu dự kiến: coordinator hiện có; S3 reviewer độc lập với writer khi thực sự có actor phù hợp; S4 integrity reviewer/tool; human owner quyết định. Chỉ mời statistician/legal theo gate cần judgment thực, không gọi 11 agent mỗi script. Cấu hình model phải lấy từ role TOML/runtime tại lúc thực thi; báo model/snapshot thực, không đoán từ nhãn giao diện. Không đề xuất mua/đổi model trong hồ sơ này.

Edit ownership: writer sở hữu script; reviewer chỉ report; evidence owner quản grants; calibration owner không mở test trước freeze; human owner quyết budget/production. Report research không chuyển thành G3/G5 acceptance.
