# Output R1 và liên kết phiên bản

Mọi output tạo ID mới, không ghi đè. `READY.json` ghi cuối; thiếu/khác digest là bundle chưa hợp lệ. Một attempt hỏng phải được giữ và đối soát trước khi dùng ID mới. Không tự xóa hoặc retry trên cùng path.

|Bundle|Nội dung cần bàn giao|
|---|---|
|Packet|manifest/READY, identity/version/hash từng input, permission/source limitations, full snapshots, canonical contracts, hai templates, hướng dẫn S3/S4 và SUPPLEMENT.md|
|Review|raw.md, normalized.json, execution.json, validation.json, manifest/READY; INVALID vẫn được lưu; source execution vẫn do coordinator xác minh|
|Report|report.md cho owner, report.json đầy đủ, manifest/READY; nếu liên kết lịch sử có revision.json nguyên byte|

Report v2 (`yciel.synthesis/2`) ghi stage, review_scope, project/script/version/hash, current reviews, missing, invalid, not_required, coverage, strengths, prioritized findings, claims, material_blockers và limitations. Findings giữ origin_role/review/hash, không tự merge. History giữ packet/report/review origins và đúng version của issue cũ. Không đưa S3(D1) vào danh sách reviews của F1.

Report version được nhận diện bằng schema + immutable bundle ID + manifest hash. Bản thay đổi tạo ID mới. `report` exit 0 chỉ là xuất hồ sơ thành công; đọc readiness và scope. `check` kiểm cơ học và với v2 tái dựng synthesis/render để so với snapshot. Không phải gate nội dung.

|Readiness|Ý nghĩa|
|---|---|
|BLOCKED_MATERIAL|Current hoặc historical material issue phải đối soát; ưu tiên hơn missing/invalid/partial, nhưng các gap vẫn hiện|
|INCOMPLETE|Thiếu role bắt buộc theo stage, invalid review, partial review/coverage, hoặc prior incomplete|
|REVISION_RECOMMENDED|Có finding/non-PASS claim hoặc issue lịch sử cần coordinator xử lý|
|REVIEW_PACKAGE_COMPLETE|Đủ hồ sơ trong scope khai; vẫn xem coverage chưa kiểm và giới hạn; không phải approval|

`workflow_effect=NONE`, `foundation_import=NOT_PERFORMED`, `owner_approval=NOT_REQUESTED_BY_TOOL`, predictive_claims_enabled=false. Không tự thay script, resolve finding, cập nhật state hoặc G3/G4/G5.

## Draft → final

Thêm `--prior-report ID --revision PATH` cùng lúc vào report của `final_integrity` v2. Prior phải là report `draft_review` v2 cùng project/script/author/mode. Thay bytes script phải có version label mới. Final không bắt buộc một S3 mới. `--prior-report` là tham chiếu đọc, không chuyển approval.

Revision `yciel.revision/1` có parent_packet_sha256, final_packet_sha256, changed_inputs, changed_scope, dispositions. changed_inputs phải đúng diff hashes/labels/provenance của các input; contracts đổi được ghi riêng trong history. Mỗi finding và mỗi prior claim non-PASS phải có đúng một disposition bằng key `(origin_review, item_type, id)`; không được bỏ mất issue hoặc tự ghép khác origin.

Disposition có action `keep|revise|reject|defer|recheck_supplied`, reason, required_recheck, evidence và recheck_claim_ids. `recheck_supplied` cần evidence từ packet cuối và claim S4 PASS hiện tại thực sự dẫn evidence đó. Ví dụ [revision fixture](../evidence/r1/lifecycle-03/inputs/revision.json). Hash/check không chứng minh recheck phù hợp về nghĩa; coordinator đọc và quyết định.

**Tất cả canonical_resolution vẫn NOT_DECIDED_BY_YCIEL. Historical material issue vẫn hiện BLOCKED_MATERIAL kể cả khi có recheck PASS.** Đây là yêu cầu đối soát ở NarrativeLab; không phải tool kết luận final còn sai. Coordinator có thể quyết định tại workflow gốc sau khi kiểm bằng chứng, giữ reference quyết định bên đó. Không có API nhập approval/resolve vào wrapper.

R1 chỉ link một draft report tới final report, không xây đồ thị revision tổng quát. Với nhiều vòng: dùng packet/review mới đúng bản, tham chiếu draft cần recheck và giữ toàn bộ disposition tại NarrativeLab. Báo cáo final không có prior được phép là scoped standalone audit, nhưng phải hiện thiếu lịch sử; không dùng nó chứng minh G3. Không nhập lịch sử v1 thành v2 bằng relabel.

`check --source-current PATH` so chín contracts đóng băng với nguồn hiện tại; drift chặn check này nhưng không phá giá trị lịch sử của `check` không có flag. Đây là quan sát tại thời điểm chạy, không tự theo dõi nguồn.
