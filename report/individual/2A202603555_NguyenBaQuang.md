# Báo cáo cá nhân · Day26 Release gate — Nguyễn Bá Quang · 2A202603555

Số liệu dưới đây lấy từ lần chạy có trace cho MSSV 2A202603555. Các trace đã được đối chiếu qua API Langfuse. [Log xác minh trace](../../submission/evidence/langfuse-traces-verified.txt).

> Mọi nhận định phải dẫn bằng chứng của chính bạn: trace id, version/digest, metric trong report, dòng audit. Không đưa key hay dữ liệu cá nhân thật vào báo cáo.

## 1. Thông tin

- Họ tên: Nguyễn Bá Quang
- MSSV (trùng `student.yaml`): 2A202603555
- Email:
- Link repository: https://github.com/nbquang04/K5-Track2-DAY26-NguyenBaQuang-2A202603555-LLMOps-AgentOps-Release-Observability
- Dataset version: ds-219c9410e7 (main), ds-1315fdcd6c (peak).
- Hệ điều hành / Python: Windows / 3.11

## 2. CP1 — Trace agent ADK

- Example 1, span tool say_hello: [8f5fbdf5cf359612ff4b60f92aa04df9](https://jp.cloud.langfuse.com/project/cmxk4f27e007zad0n4cpxnqmu/traces/8f5fbdf5cf359612ff4b60f92aa04df9). [Ảnh span tool](../../submission/evidence/cp1-trace-example1.png).
- Example 2, hello-agent-request với hai tag google-adk và cookbook và metadata example=named-trace: [3447dbad59462d8bdddaff12cac593a1](https://jp.cloud.langfuse.com/project/cmxk4f27e007zad0n4cpxnqmu/traces/3447dbad59462d8bdddaff12cac593a1). [Ảnh trace](../../submission/evidence/cp1-trace-named.png).
- Example 3, researcher rồi writer, hai generation lần lượt dùng 87 và 188 token: [ef570aaf5a843674acaafc404b9824b3](https://jp.cloud.langfuse.com/project/cmxk4f27e007zad0n4cpxnqmu/traces/ef570aaf5a843674acaafc404b9824b3). [Ảnh pipeline](../../submission/evidence/cp1-trace-pipeline.png).
- Example 4, score user-feedback = 1, NUMERIC, nhận xét “The answer was helpful.”: [64764302cc065ef40fd5cc05d467410f](https://jp.cloud.langfuse.com/project/cmxk4f27e007zad0n4cpxnqmu/traces/64764302cc065ef40fd5cc05d467410f). [Ảnh score](../../submission/evidence/cp1-trace-score.png).
- Runner async giữ OTel context của propagate_attributes trong Example 2. Trace 3447dbad59462d8bdddaff12cac593a1 cho thấy tag và metadata được truyền tới cả generation và span tool.

## 3. CP2 — Release unit và baseline

- Digest của v1: sha256:417e8368e80dc27a. [Ảnh lọc trace theo version v1](../../submission/evidence/cp2-langfuse-filter-v1.png).
- Digest băm JSON chuẩn hóa của model, params, prompt và tools. Các trường name, description và commit_message là dữ liệu mô tả nên được bỏ qua.
- Metric baseline v1: score 63,33%, category 85%, priority 50%, escalate 55%, JSON hợp lệ 95%, tool error 0%, p95 1.082 ms, cost 0,000064 USD/ticket.
- Priority yếu nhất. T005 trả P3 thay vì P2 và T007 trả P2 thay vì P1. Trace v1 T005: d4c1471fdc018b1a49b2718c73f1b203. Trace v1 T007: ee41b031b66bf571b4e419f8b8653de3.
- Khi nội dung pinned đổi, CLI từ chối tải bundle production vì digest trên đĩa khác digest đã đăng ký. Việc này bảo đảm version luôn trỏ đúng cấu hình đã được đánh giá.

## 4. CP3 — Eval gate

- INCONCLUSIVE khi so candidate chạy eval --limit 10 với baseline đầy đủ. Candidate có 10 mẫu, thấp hơn 15.
- Bundle scratch/v1-temp.yaml chạy temperature 1,2. Gate FAIL do JSON hợp lệ 85% và score giảm 23,33 điểm phần trăm.
- INCONCLUSIVE báo thiếu bằng chứng, như chỉ có 10 mẫu trong lần thử CP3. FAIL báo tiêu chí chất lượng bị vi phạm với đủ bằng chứng. Cả hai giữ nguyên production trong luồng phát hành thường.
- So với baseline phát hiện chất lượng suy giảm so với bản đang phục vụ ngay cả khi candidate đạt các ngưỡng tuyệt đối.

## 5. CP4 — Candidate và phát hành

- Bản nháp v2 giữ logix-mini, bổ sung quy tắc P1/P2/P3 và chuyển cấp. Priority tăng 30 điểm phần trăm.
- Metric v1 → v2 (bảng):

| Metric | v1 | v2 |
|---|---|---|
| score | 63,33% | 83,33% |
| category / priority / escalate | 85% / 50% / 55% | 85% / 80% / 85% |
| p95 latency | 1.082 ms | 1.107 ms |
| cost / item | 0,000064 USD | 0,000073 USD |

- P95 tăng 2,29% so với giới hạn tăng 30%. Cost tăng 14,06% so với giới hạn tăng 100%.
- PAUSED rel-b78f5e2849 khi coverage chỉ 70%, dưới ngưỡng 90%. PROMOTED rel-febe21a961 khi chấm đủ 20 ticket và gate PASS. [Log pause](../../submission/evidence/cp4-release-paused.txt) · [Log promote](../../submission/evidence/cp4-release-promoted.txt).
- [PR v2 #1](https://github.com/nbquang04/K5-Track2-DAY26-NguyenBaQuang-2A202603555-LLMOps-AgentOps-Release-Observability/pull/1) đã merge sau khi gate PASS trên baseline v1. [GitHub Actions](https://github.com/nbquang04/K5-Track2-DAY26-NguyenBaQuang-2A202603555-LLMOps-AgentOps-Release-Observability/actions/runs/48996577447) · [Ảnh check trên PR](../../submission/evidence/cp4-pr-green.png) · [Ảnh run xanh](../../submission/evidence/cp4-actions-green.png).
- Ticket T005 trả P3 ở v1 (d4c1471fdc018b1a49b2718c73f1b203) và P2 ở candidate v2 (b7639346956c509b7b6c51c42ebc19de), khớp nhãn chuẩn P2. [Ảnh v1](../../submission/evidence/cp4-trace-v1-T005.png) · [Ảnh v2](../../submission/evidence/cp4-trace-v2-T005.png).

## 6. CP5 — Báo cáo sự cố hotfix

- Ngày 12/12/2026, giờ Việt Nam. 15:03:04 gate chặn (rel-723516d13c); 15:03:10 override (rel-5faf9e1acc); eval sau override ghi score 50%; 15:03:14 rollback (rel-bb82bc35c5).
- **Thay đổi trong hotfix:** temperature tăng từ 0,2 lên 1,3. T024, T042 và T049 cho JSON lỗi trong report candidate có trace. Score giảm từ 83,33% xuống 50%.
- Temperature tăng làm JSON hỏng ở T024 (ef4f0af97e7dc75f9d2ed1fd6fe94268) và T042 (077643436e5c315bbe8bb1311c69b079). JSON hợp lệ còn 85% dưới ngưỡng 95%, còn score giảm 33,33 điểm phần trăm, vượt ngưỡng 2 điểm. [Ảnh T024](../../submission/evidence/cp5-trace-hotfix-1.png) · [Ảnh T042](../../submission/evidence/cp5-trace-hotfix-2.png).
- **Chỉ dùng ngưỡng tuyệt đối:** Gate vẫn bắt lỗi vì JSON hợp lệ 85% thấp hơn yêu cầu 95%.
- Override dùng emergency-promotion-v1 với lý do diễn tập và ticket INC-26. Khi vận hành thật, cần người có thẩm quyền phê duyệt và theo dõi tác động sau khi dời nhãn.
- Rollback bằng rollback --to-version 2 với lý do khôi phục chất lượng và mã INC-26. Audit ghi v2 trở lại production 4 giây sau override, gồm cả lần eval chen giữa. CLI chỉ dời nhãn về version đã đăng ký, nên không cần build hay deploy lại.
- Yêu cầu review thay đổi decoding và giữ cả check JSON hợp lệ lẫn score_drop. Sau override cần theo dõi hai metric này và giữ sẵn version rollback.
- [PR hotfix #2](https://github.com/nbquang04/K5-Track2-DAY26-NguyenBaQuang-2A202603555-LLMOps-AgentOps-Release-Observability/pull/2) bị chặn và không merge. [GitHub Actions](https://github.com/nbquang04/K5-Track2-DAY26-NguyenBaQuang-2A202603555-LLMOps-AgentOps-Release-Observability/actions/runs/48996809478) · [Ảnh check trên PR](../../submission/evidence/cp5-pr-red.png) · [Ảnh run đỏ](../../submission/evidence/cp5-actions-red.png). Bundle hotfix được lưu trong commit hồ sơ nộp để có thể tái hiện audit. Nhãn production trỏ về v2.

## 7. Bonus (bỏ trống nếu không làm)

- B1 — Hai test kiểm tra session cũ giữ cohort khi tăng tỷ lệ, khi đóng rồi mở lại được gán lại, và khi abort chỉ session mới về stable. Bucket cố định vẫn có thể đổi cohort nếu mỗi lượt đem so với tỷ lệ mới.
- B2 — Drift: PSI 0,6081. Tỷ lệ giao trễ tăng từ 30% lên 57,5%. Khi eval v2 trên bộ peak, score tăng từ 83,33% lên 85% và priority từ 80% lên 85%.

## 8. Khó khăn và cách xử lý

- Gemini 2.5 Flash trả 404 NOT_FOUND cho tài khoản mới. CP1 chạy thành công sau khi đổi GEMINI_MODEL sang gemini-3.5-flash-lite và cài thêm opentelemetry-util-genai trong môi trường ảo. GitHub không tạo run tự động từ sự kiện pull_request trong lần thử này. Hai run dùng workflow_dispatch của workflow gốc trên đúng commit của hai PR. Trạng thái eval-gate (manual dispatch) trên mỗi PR dẫn đến run tương ứng. Pytest ban đầu bị WinError 5 ở thư mục tạm Windows và pass đủ 11 test khi dùng --basetemp trong .venv.

## 9. Tự đánh giá

- Điểm tự chấm tạm tính theo `RUBRIC.md`: **90/100**, bonus **8/10**. Điểm chính thức còn phụ thuộc test ẩn, việc chấp nhận bằng chứng CI chạy thủ công và xác nhận nộp bài trên LMS.
  - **C1 — 10/10.** Có đủ bốn ảnh trace, gồm span tool, metadata, hai agent trong pipeline và score `user-feedback = 1`.
  - **C2 — 14/15.** Có digest, report v1, ảnh lọc theo version và hai trace minh họa lỗi `priority`. Điểm test ẩn chưa xác nhận.
  - **C3 — 23/25.** Có log INCONCLUSIVE khi chỉ có 10 mẫu và log FAIL khi tăng temperature. Điểm test ẩn chưa xác nhận.
  - **C4 — 17/20.** V2 tăng độ chính xác `priority` từ 50% lên 80%, có audit PAUSED và PROMOTED, cùng ảnh so sánh T005. Check xanh lấy từ run GitHub Actions kích hoạt thủ công trên commit của PR.
  - **C5 — 18/20.** Hotfix bị chặn do JSON hợp lệ còn 85% và score giảm 33,33 điểm phần trăm. Có hai trace lỗi, audit override với INC-26 và rollback về v2. Check đỏ cũng lấy từ run kích hoạt thủ công.
  - **C6 — 8/10.** Báo cáo, report và ảnh bằng chứng đã có trên `main`. Việc nộp link qua LMS chưa được xác nhận.
  - **B1 — 4/5.** Hai test canary pass, kiểm tra session đang mở giữ cohort khi tăng tỷ lệ và khi abort. Điểm test ẩn chưa xác nhận.
  - **B2 — 4/5.** Đã đo PSI 0,6081 và chạy eval trên dữ liệu cao điểm. Có thể dùng PSI trên 0,2 làm tín hiệu xem xét drift, rồi đối chiếu thêm cỡ mẫu và các kỳ liên tiếp trước khi nâng cảnh báo. Điểm test ẩn chưa xác nhận.
- Điều em học được nhiều nhất là cách nối một quyết định phát hành với bằng chứng cụ thể. Lần v2 chỉ chấm được 70% ticket thì gate tạm dừng dù score quan sát được cao hơn v1. Lần hotfix có đủ dữ liệu, gate chặn dựa trên hai chỉ số và trace T024, T042 giúp xác định lỗi JSON sau khi tăng temperature. Khi cần khôi phục, nhãn `production` quay về đúng digest của v2 đã đăng ký.

## 10. Tài liệu tham khảo

- Tài liệu đã dùng: CHECKPOINTS.md, RULES.md, Google ADK workflow docs và Langfuse Google ADK cookbook.
- Công cụ AI đã dùng: Codex hỗ trợ triển khai TODO, soạn bản nháp v2, viết test canary và diễn tập offline.
