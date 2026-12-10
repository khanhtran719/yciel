# Kết quả kiểm tra artifact — 10/12/2026

Đây là kiểm tra hồ sơ nghiên cứu, **không phải thực nghiệm AI, independent review hoặc predictive validation**. [Receipt JSON](artifact-verification.json), [lượt đầu giữ nguyên](artifact-verification-first-pass.json), [script tái kiểm](verify_artifacts.py).

- PASS: đủ 51tệp deliverable nêu đích danh; CSV/JSON parse và columns; local links;31 scholarly/13 FULL_SECTIONS; mappings bibliography/fulltext;114 retrieval hashes khớp cache;12 competitors/58 criteria/31 skill contracts/14 protocols;27 core answers;0 experiment runs được ghi đúng.
- PASS trong phạm vi hạn chế: example phù hợp các keywords đang dùng trong schema; local refs/required/types/ranges/enum/const/allOf/if/then/else;5 negative examples bị từ chối. Đây là evaluator hẹp do phiên này viết, không full standards conformance validator. Không gọi các example này là EXP-010/014.
- PASS: ba script hashes không đổi; phép tính budget và ledger mô phỏng đúng trong scope. Không kiểm industry facts, daily liquidity ở các kỳ gộp hoặc hiệu quả khán giả từ các phép tính.
- INCONCLUSIVE: toàn Narrative Lab giữ nguyên. HEAD thay đổi nhiều lần và có untracked work bên ngoài task. First-pass kiểm sạch trả FAIL đúng quan sát, giữ receipt; final phân loại tính bất biến toàn repo là không xác nhận được vì concurrent work. YCIEL không viết vào repository đó và không hoàn tác thay đổi của người khác.
- NOT_RUN: full Draft2020-12 validation bằng jsonschema/Ajv vì không có trong installed runtimes đã kiểm. Không cài dependency. Trước implementation cần chạy standards validator và semantic permission checks thật.
- NOT_RUN: human panel/listening, repeated/cross-model evaluation, authenticated API/300 video collection, owner outcomes, independent red team và EXP-001–014.

Lượt truy xuất bổ sung đóng gaps provenance:8 fulltext re-fetch trùng byte với cache đã dùng, không tăng số paper hoặc tự biến re-fetch thành deep review mới. [Đối chiếu](fulltext-provenance-recheck.json). Source cache ở /private/tmp có thể bị xóa; hồ sơ giữ URL/date/hash và diễn giải, không tái phân phối toàn bài. Re-fetch tương lai có thể đổi bytes; HTTP200 không là content/claim verification.

Re-run: từ workspace chạy `python3 research/youtube-content-intelligence/evidence/verify_artifacts.py`. Một số inputs là attachment và cache cục bộ; nếu mất phải ghi missing, không suy pass. Local links chỉ kiểm tồn tại path, không kiểm anchor hoặc mọi URL từ xa.
