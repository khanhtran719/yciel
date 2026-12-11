# Kiểm chứng R1 — phạm vi và lịch sử sửa

**Kết quả cuối:** 33/33 tests, lifecycle-03 và preservation-delivery PASS (exit 0); mechanical validator PASS. Claim chỉ local CLI/filesystem/fixture contracts. Owner acceptance còn chờ.

Record hiện hành: [verification.json](verification.json); receipts immutable ở check-evidence theo record-path namespace riêng. Record trước R1 không bị sửa để chứng nhận mã mới. Đây là self-review của cùng coordinator theo yêu cầu chỉ một invocation; không có reviewer phần mềm độc lập.

## Lịch sử thực thi

- Phiên 62069 được thu exit 1: log [preimplementation-tests.txt](preimplementation-tests.txt) chạy 28 tests, 10 fail do intake/2 chưa được triển khai, 18 test cũ pass. Import TestCase vào globals làm discovery chạy lặp test cũ.
- Đổi import module để loại discovery lặp. [Preimplementation corrected](preimplementation-tests-corrected.txt): 10 tests, 10 fail vì hợp đồng mới chưa tồn tại. Đây là baseline feature coverage, không phải bằng chứng reviewer phát hiện sai nội dung.
- [Attempt triển khai 01](implementation-attempt-01.txt): 10 R1 tests pass.
- Bổ sung các ca biên có ý nghĩa (title/concept riêng, missing/invalid/NA, revision identity/recheck, image/history tamper). [Coverage RED](coverage-counterexample-red.txt): 15 tests, 1 failure; validator đã nhận ASSESSED promise chỉ có locator script. Sửa để bắt buộc promise evidence và alignment asset evidence; [GREEN](coverage-counterexample-green.txt): 15 pass.
- [Final report coverage RED](final-report-coverage-red.txt): một test lỗi do final report không có narrative coverage của bản hiện tại. Bổ sung NOT_ASSESSED ngoài scope stage và strengths của draft có nhãn lịch sử, không chuyển assessment sang F1. [Full suite trước receipts](full-suite-before-receipts.txt): 33 pass (18 cũ + 15 R1).
- [Demo attempt 01](lifecycle-attempt-01.txt) pass cho bản renderer ban đầu; bundle lifecycle-01 giữ nguyên nhưng không phải demo hiện hành sau thay renderer. Lifecycle-02 là attempt trước kiểm malformed intake; lifecycle-03 là demo hiện hành cho scope cuối.
- Rà đầu vào phát hiện JSON không phải object gây traceback thay vì BLOCKED có kiểm soát. Đã bổ sung phản ví dụ vào suite; các attempts RED/GREEN tương ứng được giữ trong record hiện hành.
- Một lệnh shell chưa quote glob bị zsh từ chối trước khi chạy test; vài lệnh ghi tài liệu có lỗi escape newline/syntax, Python không thực thi body. Một patch sai context cũng không áp dụng. Sau đó ghi lại thành công; không coi các lỗi thao tác này là test pass hoặc nội dung đánh giá.

## Các check cần đạt

|Check|Phạm vi thực sự kiểm|
|---|---|
|unit-integration|33 tests CLI/filesystem: 18 regression v1, 15 R1; exact quotes/ranges/hashes, read scope, receipt, independent-mode contract, missing/invalid/partial, material, image modality, stage/history/rechecks, stale context/contract, exclusive writes và interruption fixture|
|lifecycle-demo|Tạo fixture D1/P1/S3 → disposition → F1/P2/S4; current PASS không tự đóng historical material finding; không gọi reviewer/model|
|preservation-delivery|416 baseline hashes, ba approved hashes, v1 bundle readback, source refs/HEAD/status trong observed scope, current demo readback, links và imports standard library|
|mechanical validator|Đối chiếu record/scenario mapping/receipt exits/scope hashes; không đánh giá ngữ nghĩa hoặc cấp owner approval|

Commands/cwd, exit codes và hashes nằm trong record/receipts. Chỉ trạng thái cuối cùng PASS cho scope hiện tại mới được dùng làm claim. Các attempts thất bại và scope cũ vẫn tồn tại. Một receipt test trước sửa không chứng nhận implementation sau sửa.

## Giới hạn còn lại

Không chạy reviewer thật, không chứng minh independent/full read hoặc chất lượng phát hiện. Không test image model, tính kinh tế/pháp lý thật, người nghe/audio, audience uplift, market/predictive validity, time saving hay superiority so với S3/S4. Không benchmark/stress/power-loss/full-disk/adversarial filesystem. Liên kết R1 chỉ một draft→final; canonical disposition và nhiều vòng revision ở NarrativeLab. NOT_APPLICABLE/coverage scope và applicability của recheck cần người/agent có trách nhiệm đọc, không suy từ hash.

Nguồn NarrativeLab chỉ quan sát chín canonical references, AGENTS.md, Git HEAD/status. Không đọc nội dung commission FLAGSHIP-018. Source clean và hashes giống baseline chỉ chứng minh phạm vi quan sát tại thời điểm chạy, không phải giám sát mọi thao tác trên máy. Không external invocation, message dispatch, network/model dependency, production change hoặc push trong R1.
