# Checklist triển khai

Dùng cùng [kế hoạch dự án](plan.md). Các mục dưới đây là công việc bàn giao cho Antigravity và nhóm sinh viên.

**Tiến độ ghi nhận.** Đã hoàn thành báo cáo lý thuyết lần 1 (`bao-cao/lan-1-ly-thuyet.md`), mô phỏng E1/S1 trên trình duyệt ngoại tuyến, kiểm chứng nền tảng `U1`, cô lập VM (`EV_ISO_02`, snapshot `SNAP_ISOLATED_CLEAN`), thực nghiệm thật trên VM cho `T0` (+ `Procmon64`), `T1` (+ `Procmon64` + thanh cảnh báo chặn), `K1` (mật khẩu sai/đúng), diễn tập khôi phục `M3.1` (`EV_M3_07A/07B`), niêm phong `MANIFEST_SHA256.txt`, `bao-cao/lan-3-ung-pho.md`, kịch bản demo/phản biện (`lab/demo-va-phan-bien.md`) và bản báo cáo tổng kết 3 chương chuẩn ICTU (`bao-cao/bao-cao-tong-ket.docx`). Ca `T2` giữ trạng thái **Chưa thực nghiệm — thiếu chữ ký VBA được phê duyệt**. Còn lại: quay video/demo trực tiếp (`M2.5`) và mở Word nhấn `Ctrl+A` → `F9` xuất PDF bản in (`M3.3`).

## Lần 1 · Báo cáo lý thuyết

- [x] **M1.1 · Ngày 1–2 · Bảo.** Viết khái niệm, đặc điểm, phân loại, lịch sử và tác hại. Kiểm tra các mốc WM/Concept, Melissa và thay đổi chính sách Office có nguồn.
- [x] **M1.2 · Ngày 1–4 · Tâm.** Viết chuyên đề VBA, sơ đồ hai nhánh email và mạng xã hội, điều kiện thực thi và ma trận dấu hiệu/phòng chống. Có thể làm song song M1.1.
- [x] **M1.3 · Ngày 5 · Cả nhóm.** Gộp thành `bao-cao/lan-1-ly-thuyet.md`. Kiểm tra trích dẫn và chốt phạm vi VM trước lần 2. Cần M1.1–M1.2.

## Lần 2 · Kịch bản, thực nghiệm và demo

- [x] **M2.1 · Ngày 6–7 · Bảo.** Chuẩn bị VM và cặp tệp mẫu. Làm U1, xác minh antivirus đang hoạt động, cập nhật Windows và Office, ghi phiên bản và mốc kiểm tra rồi tạo snapshot trước khi thử mẫu. Cần M1.3.
- [x] **M2.2 · Ngày 6–7 · Tâm.** Dựng E1/S1 trong `lab/demo-email-mxh.html`. Lưu `lab/kich-ban.md`, `lab/bien-ban.md` và `lab/demo.md` với đủ mã E1, S1, T0–T2, U1 và K1. Xác minh điều kiện VM khi M2.1 sẵn sàng.
- [x] **M2.3 · Ngày 8–9 · Cả nhóm.** Chạy T0–T2 theo điều kiện VM và ghi minh chứng. Cần M2.1–M2.2. Mỗi ảnh/nhật ký trong `lab/minh-chung/` khớp với mã ca, lượt, thời điểm và biên bản. *(Đã hoàn tất `T0` và `T1` kèm log `Procmon64` thật; `T2` ghi `Chưa thực nghiệm — thiếu chữ ký VBA được phê duyệt` theo handoff).*
- [x] **M2.4 · Ngày 8–9 · Tâm.** Làm K1 với tệp Word chứa dữ liệu giả. Ghi hai kết quả mở tệp với mật khẩu sai và đúng. Cần Word desktop đã sẵn sàng từ M2.1.
- [ ] **M2.5 · Ngày 10 · Tâm, Bảo duyệt.** Quay video hoặc tập demo trực tiếp sau M2.2–M2.4. Kiểm tra hai kênh và từng điểm chặn trình bày đúng vai trò. Đối chiếu video với minh chứng và dữ liệu mô phỏng có nhãn. *(Đã soạn kịch bản chi tiết 7p20s tại `lab/demo-va-phan-bien.md`, chờ nhóm quay/trình diễn).*

## Lần 3 · Ứng phó và báo cáo tổng kết

- [x] **M3.1 · Ngày 11–12 · Bảo.** Viết `bao-cao/lan-3-ung-pho.md`, diễn tập phân luồng và khôi phục VM. Ghi bằng chứng xác minh trước và sau khôi phục. Dùng kết quả M2.3.
- [x] **M3.2 · Ngày 13–14 · Tâm.** Viết ma trận kiểm soát và biên tập `bao-cao/bao-cao-tong-ket.docx` từ M1.3, M2.1–M2.5 và M3.1. Dùng dàn trang 33 trang và đối chiếu mỗi kết luận thực nghiệm với mã ca.
- [ ] **M3.3 · Ngày 15 · Cả nhóm.** Áp dụng mẫu giảng viên nếu đã nhận. Xuất `bao-cao/bao-cao-tong-ket.pdf`, kiểm tra có ít nhất 30 trang nội dung chính, rà mục lục, hình, bảng và lề trên PDF rồi in và kiểm tra bản giấy.
