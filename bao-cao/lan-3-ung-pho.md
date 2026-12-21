# Báo cáo lần 3 — Phương án xử lý và khắc phục sự cố mã độc Macro

Tài liệu này cung cấp nội dung chuẩn hóa cho **Chương 3 (3,0 điểm — Tiêu chí 8, 9, 10)** của báo cáo tổng kết, bảo đảm tính đối xứng 1–1 với ba kịch bản mô phỏng trong Chương 2 (`E1`/`S1`, `T0`–`T2`, và `U1`/`K1`), tuân thủ khung ứng phó sự cố **NIST SP 800-61 Rev. 3** [12] và khuyến nghị kiểm soát macro của Microsoft [1], [6]–[11].

---

## 3.1. Quy trình chuẩn tiếp nhận và ứng phó sự cố an toàn thông tin

### 3.1.1. Khung quy trình 4 bước theo NIST SP 800-61 Rev. 3

Theo khuyến nghị của Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ (**NIST SP 800-61 Rev. 3**), hoạt động ứng phó sự cố liên quan đến tài liệu Office chứa macro không bắt đầu khi mã độc đã bùng phát mà được tổ chức thành chu trình khép kín bốn giai đoạn:

1. **Chuẩn bị (Preparation):** Thiết lập trước chính sách chặn macro mặc định trong Microsoft Office Trust Center (`VBAWarnings = 2` đối với tệp nội bộ cần thông báo, chặn mặc định tệp có nhãn *Mark of the Web* từ Internet), duy trì Microsoft Defender ở trạng thái bảo vệ thời gian thực kèm cập nhật chữ ký định kỳ, cập nhật bản vá Windows/Office, xây dựng bản sao lưu sạch ngoại tuyến (hoặc snapshot nền `SNAP_BASELINE_PRE_RUN` trong môi trường lab) và công bố kênh tiếp nhận phản ánh nội bộ.
2. **Phát hiện và Phân tích (Detection and Analysis):** Tiếp nhận thông báo từ người dùng hoặc cảnh báo hệ thống (cổng thư, nền tảng mạng xã hội, thanh cảnh báo Office, cảnh báo Defender). Thực hiện phân loại mức độ dựa trên bằng chứng thực chất: phân biệt rạch ròi giữa **mới tiếp nhận / bị thanh cảnh báo chặn** (như ca `T1`) với **nghi ngờ người dùng đã bấm kích hoạt nội dung động**. Mọi sự kiện phải gắn mốc thời gian theo múi giờ thống nhất (`UTC+7`) và mã băm toàn vẹn `SHA-256` của tệp nghi vấn.
3. **Ngăn chặn, Loại bỏ và Khôi phục (Containment, Eradication, and Recovery):** Tùy theo kết quả phân luồng, tiến hành cô lập máy trạm khỏi mạng, thu giữ nguyên trạng mẫu và nhật ký liên quan trước khi xử lý, loại bỏ tác nhân hoặc khôi phục máy trạm về trạng thái sạch đã xác minh, sau đó kiểm tra lại toàn bộ cấu hình bảo mật trước khi đưa vào vận hành trở lại.
4. **Rút kinh nghiệm và Phòng ngừa tái diễn (Post-Incident Activity):** Đối chiếu lại chuỗi sự kiện (kênh tiếp nhận → dấu hiệu nhận diện → chốt chặn), cập nhật bộ quy tắc lọc cổng thư, bổ sung cảnh báo nhận thức cho người dùng và hoàn thiện biên bản đóng sự cố.

### 3.1.2. Phân công vai trò, mốc thời gian và tiêu chí đóng sự cố

| Giai đoạn | Vai trò phụ trách chính | Mục tiêu thời gian (đề xuất) | Đầu ra xác minh bắt buộc |
| --- | --- | --- | --- |
| Tiếp nhận & Phân luồng | Đầu mối tiếp nhận / Sinh viên trực | <= 15 phút từ khi báo cáo | Mã sự cố, thời điểm `UTC+7`, xác định Luồng 1 hay Luồng 2 |
| Ngăn chặn & Bảo toàn chứng cứ | Đinh Gia Bảo (`dtc245220019`) | <= 30 phút (Luồng 2: ngắt mạng ngay) | Ảnh chụp màn hình, `SHA-256` tệp mẫu, log Defender/Procmon (nếu có) |
| Loại bỏ & Khôi phục | Đinh Gia Bảo & Trần Đặng Công Tâm | <= 2 giờ trên môi trường lab | Ảnh xác minh khôi phục từ `SNAP_BASELINE_PRE_RUN`, `VBAWarnings = 2` |
| Rà soát & Đóng sự cố | Trần Đặng Công Tâm (`dtc245220005`) | Trong ngày làm việc | Biên bản đóng sự cố, cập nhật ma trận phòng tránh |

**Tiêu chí đóng sự cố:** Chỉ đóng sự cố khi đạt đủ 4 điều kiện: (1) tệp nghi vấn đã được cách ly và ghi nhận `SHA-256`; (2) thiết bị nghi nhiễm đã được khôi phục về trạng thái sạch hoặc xác minh không phát sinh thực thi; (3) chính sách chặn macro (`VBAWarnings`), trạng thái bảo vệ thời gian thực Defender và bản vá hệ thống được kiểm tra lại đạt chuẩn; (4) các bên liên quan đã ghi nhận bài học phòng ngừa vào báo cáo.

---

## 3.2. Phương án xử lý sự cố tiếp nhận tài liệu Macro qua Email và Mạng xã hội *(Đối xứng mục 2.2 · Tiêu chí 8)*

### 3.2.1. Phát hiện và khoanh vùng sự cố trên hai kênh tiếp nhận

- **Đối với kênh Thư điện tử (`E1`):** Dấu hiệu phát hiện gồm thư có tệp đính kèm định dạng hỗ trợ macro (`.xlsm`, `.docm`, `.dotm`), gửi ngoài luồng công việc dự kiến, tiêu đề tạo áp lực khẩn cấp hoặc tên miền gửi sai lệch. Thao tác khoanh vùng: giữ nguyên thư ở trạng thái chưa mở tệp đính kèm, trích xuất thông tin nhận dạng thư (người gửi, tiêu đề, thời điểm nhận, tên tệp), truy vết xem có bao nhiêu hộp thư nội bộ khác cùng nhận tệp để ngăn chuyển tiếp dây chuyền.
- **Đối với kênh Mạng xã hội / Nhắn tin (`S1`):** Dấu hiệu phát hiện gồm liên kết rút gọn hoặc tệp `.xlsm`/`.docm` chia sẻ trong hội thoại/nhóm từ tài khoản quen nhưng văn phong hoặc ngữ cảnh bất thường. Thao tác khoanh vùng: ngừng mở liên kết/tệp, kiểm tra lại qua kênh độc lập (gọi điện trực tiếp cho chủ tài khoản) để xác định tài khoản có bị chiếm quyền hay không, đồng thời rà soát danh sách thành viên nhóm đã tiếp cận tệp chia sẻ.

### 3.2.2. Loại bỏ nguyên nhân và khôi phục trạng thái an toàn

- Trên hệ thống thư: quản trị viên thực hiện thu hồi/cách ly thư khỏi các hộp thư liên quan, chặn địa chỉ hoặc tên miền phát tán trên cổng lọc thư.
- Trên nền tảng mạng xã hội: sử dụng chức năng báo cáo vi phạm/lừa đảo của nền tảng, thu hồi bài đăng/tệp trong nhóm và phát thông báo cảnh báo tới các thành viên trong nhóm để không tải hoặc mở tệp.
- Trên máy trạm đã lỡ tải tệp về ổ đĩa (nhưng chưa mở hoặc chưa bật macro): ghi nhận đường dẫn và `SHA-256` phục vụ đối chiếu, sau đó xóa vĩnh viễn hoặc chuyển vào vùng cách ly theo quy trình.

### 3.2.3. Biện pháp phòng ngừa và kiểm chứng kết quả

- Bật quy tắc chặn/cách ly tệp Office chứa macro từ người gửi ngoài tại cổng thư điện tử; thực thi cơ chế gắn nhãn nguồn Internet (*Mark of the Web*) đối với mọi tệp tải từ trình duyệt và trình khách thư.
- Chuẩn hóa phản xạ 3 bước cho người dùng cuối (như đã mô phỏng ở `E1`/`S1`): **Không mở ngay — Xác minh ngoài kênh — Báo cáo đầu mối ATTT**.
- *Lưu ý minh chứng kiểm chứng lại:* Khi hoàn tất chạy các ca VM ở Mốc 2, sử dụng chính kịch bản `E1`/`S1` kết hợp `T1` để kiểm chứng rằng tệp tiếp nhận từ nguồn ngoài bị Trust Center chặn hoàn toàn khi giữ nguyên chính sách mặc định.

---

## 3.3. Phương án xử lý sự cố phát hiện hoặc nghi ngờ thực thi Macro VBA trên máy trạm *(Đối xứng mục 2.3 · Tiêu chí 9)*

### 3.3.1. Phân luồng phát hiện và khoanh vùng trên máy trạm

Khi người dùng báo đã mở tệp Excel/Word chứa macro, đội ứng phó thực hiện phân luồng thành hai nhánh:

- **Luồng 1 — Chỉ xuất hiện thanh cảnh báo chặn (như trạng thái thiết kế ca `T1`):** Người dùng nhìn thấy thanh thông báo màu vàng/đỏ chặn macro của Office và **chưa** nhấn nút *Enable Content*. Dựa trên nguyên tắc chống suy diễn sai đã nêu ở Chương 1 và Chương 2, sự kiện này chứng tỏ chốt chặn Trust Center đã hoạt động. Thao tác khoanh vùng: đóng ứng dụng Office an toàn, ghi nhận ảnh chụp màn hình cảnh báo, lấy `SHA-256` tệp mẫu và quét nhanh bằng Microsoft Defender để xác nhận không có dấu hiệu thực thi.
- **Luồng 2 — Nghi ngờ đã thực thi macro (người dùng đã bấm *Enable Content* hoặc xuất hiện thay đổi dữ liệu/tiến trình con bất thường):** Ngay lập tức **ngắt kết nối mạng** của máy trạm (trên VMware là ngắt *Network Adapter*, tắt *Shared Folders*, *Clipboard* và *Drag & Drop*) để cắt đứt khả năng phát tán hoặc liên lạc ra ngoài; báo ngay cho người phụ trách ATTT; không tắt nguồn đột ngột trước khi bảo toàn bộ bằng chứng tối thiểu (ảnh màn hình hiện trạng, tệp mẫu, nhật ký Windows Event/Defender/Process Monitor nếu đang bật).

### 3.3.2. Loại bỏ tác nhân và quy trình diễn tập khôi phục VM

Trong môi trường thử nghiệm VMware của đề tài, quy trình diễn tập khôi phục máy trạm cho Luồng 2 được thiết kế chuẩn từ snapshot sạch **`SNAP_BASELINE_PRE_RUN`** đã lưu ở bước `U1`:

1. **Trước khi khôi phục:** Chụp ảnh xác minh trạng thái trước khôi phục (ghi nhận tệp nghi vấn, thông số cấu hình hiện hành, giờ `UTC+7`) và xuất bản sao nhật ký ra ngoài vùng lưu trữ minh chứng.
2. **Thực hiện khôi phục:** Trên VMware Workstation, chọn `Snapshot -> Revert to Snapshot -> SNAP_BASELINE_PRE_RUN` (hoặc `SNAP_T1_BLOCK_VBA` sau khi cô lập) để đưa toàn bộ hệ điều hành, registry và hệ thống tệp về trạng thái sạch đã kiểm chứng trước khi mở mẫu.
3. **Xác minh sau khôi phục:** Kiểm tra lại dịch vụ Microsoft Defender (`RealTimeProtectionEnabled = True`), xác nhận tệp nghi vấn không còn tồn tại trong vùng làm việc, kiểm tra `HKCU\Software\Microsoft\Office\16.0\Excel\Security\VBAWarnings = 2` và `AccessVBOM = 0`, chụp ảnh xác nhận máy ảo đã sạch hoàn toàn.

| Bước diễn tập | Thời điểm (`UTC+7`) | Người thực hiện | Bằng chứng đã thu thập | Trạng thái hiện tại |
| --- | --- | --- | --- | --- |
| 1. Ghi nhận hiện trạng nghi vấn & cô lập VM | `2026-12-19 18:40:15 +07:00` | Đinh Gia Bảo | [EV_M3_07A_PRE_RECOVERY.png](../lab/minh-chung/EV_M3_07A_PRE_RECOVERY.png) + `SHA-256` mẫu nghi vấn | **Đạt** |
| 2. Hoàn nguyên VM về `SNAP_ISOLATED_CLEAN` | `2026-12-19 18:41 +07:00` | Đinh Gia Bảo | Lệnh hoàn nguyên snapshot `SNAP_ISOLATED_CLEAN` trên VMware Workstation | **Đạt** |
| 3. Xác minh hậu khôi phục (`Defender`, `VBAWarnings`) | `2026-12-19 18:42:29 +07:00` | Trần Đặng Công Tâm | [EV_M3_07B_POST_RECOVERY_VERIFIED.png](../lab/minh-chung/EV_M3_07B_POST_RECOVERY_VERIFIED.png) · [M3_recovery_verify.txt](../lab/minh-chung/logs/M3_recovery_verify.txt) | **Đạt** |

### 3.3.3. Biện pháp phòng ngừa và gia cố chính sách VBA

- Giữ nguyên chế độ chặn macro từ Internet của Microsoft Office; tuyệt đối không dùng tùy chọn *Enable all macros* trong môi trường làm việc thực tế.
- Áp dụng mô hình tin cậy theo chữ ký số (*Disable all macros except digitally signed macros*) kết hợp danh mục **Trusted Publishers** được phê duyệt tập trung qua Group Policy. Chỉ ký số bằng chứng thư nội bộ đã thẩm định, tách biệt rõ với chứng thư thử nghiệm không hợp lệ (như tình trạng thiếu chữ ký hợp lệ đã ghi nhận trung thực ở ca `T2`).
- Kích hoạt quy tắc **Attack Surface Reduction (ASR)** trên Microsoft Defender (nếu triển khai ở môi trường doanh nghiệp) để chặn ứng dụng Office tạo tiến trình con trái phép.

---

## 3.4. Phương án xử lý sự cố thiếu cập nhật nền tảng và bảo vệ chống phơi nhiễm dữ liệu tài liệu *(Đối xứng mục 2.4 · Tiêu chí 10)*

### 3.4.1. Phát hiện và khoanh vùng lỗ hổng nền tảng, phơi nhiễm dữ liệu

- **Rủi ro nền tảng (liên kết ca `U1`):** Qua thực tế kiểm chứng `U1` trên VM cho thấy trước khi cập nhật, cơ sở dữ liệu nhận diện Defender của máy ảo ở phiên bản cũ (`1.303.25.0` ngày `24/09/2019`) và các bản vá Windows gần nhất ghi nhận từ `05/05/2023`. Nếu đưa máy trạm ở trạng thái này vào sử dụng thực tế, kẻ tấn công có thể qua mặt bộ nhận diện cũ hoặc khai thác lỗ hổng phân tích cú pháp Office chưa vá.
- **Rủi ro phơi nhiễm dữ liệu tài liệu (liên kết ca `K1`):** Các tệp Word/Excel lưu trữ nội bộ hoặc gửi qua kênh chia sẻ nếu không có lớp bảo vệ truy cập ở cấp tệp sẽ bị đọc trực tiếp khi tài khoản hoặc thiết bị bị xâm nhập.

### 3.4.2. Khắc phục nền tảng và kiểm soát toàn vẹn, bí mật dữ liệu

- **Khắc phục cập nhật:** Duy trì cập nhật tự động cho Microsoft Defender (`Update-MpSignature` đưa lên `1.463.651.0`), Windows Update và kênh cập nhật Office định kỳ; kiểm tra định kỳ các mã bản vá bảo mật (KB) và phiên bản Engine.
- **Bảo vệ dữ liệu đa lớp (phân định rõ vai trò từng lớp):**
  - *Lớp ứng dụng / tệp đơn lẻ (`K1`):* Dùng tính năng **Encrypt with Password** của Word/Excel với mật khẩu mạnh; lưu trữ mật khẩu tách biệt (qua trình quản lý mật khẩu), tuyệt đối không gửi chung kênh với tệp đính kèm.
  - *Lớp thiết bị (Data at Rest):* Bật mã hóa toàn ổ đĩa **BitLocker** để bảo vệ dữ liệu nếu máy tính xách tay hoặc ổ cứng bị thất lạc.
  - *Lớp đường truyền (Data in Transit):* Bắt buộc giao thức **HTTPS/TLS** [11] khi truyền tải qua cổng thư và kho lưu trữ đám mây (lưu ý TLS không thay thế cho việc kiểm tra mã độc trong nội dung tệp).
  - *Kiểm soát toàn vẹn:* Sử dụng hàm băm **SHA-256** (`Get-FileHash`) để đối chiếu tính nguyên vẹn của tệp mẫu và tệp quan trọng trước và sau truyền tải/lưu trữ.

### 3.4.3. Ma trận giải pháp phòng tránh – phát hiện – khắc phục tổng hợp

| Nhóm biện pháp | Mục tiêu kiểm soát | Đối tượng / Lớp áp dụng | Người phụ trách | Bằng chứng / Trạng thái |
| --- | --- | --- | --- | --- |
| **Phòng tránh** | Chặn macro nguồn Internet và macro chưa ký | Office Trust Center (`VBAWarnings = 2`, MotW) | Quản trị hệ thống / Bảo | Đã xác minh giữ nguyên `VBAWarnings = 2` |
| **Phòng tránh** | Chỉ cho phép macro đã phê duyệt chữ ký số | Danh mục `Trusted Publishers` + ký số nội bộ | Quản trị ATTT | Ghi nhận điều kiện tiên quyết từ ca `T2` |
| **Phòng tránh** | Xác minh nguồn tài liệu trước khi mở | Người dùng cuối trên Email (`E1`) & MXH (`S1`) | Toàn bộ người dùng / Tâm | Đã minh họa ở `demo-email-mxh.html` (`E1`, `S1`) |
| **Phòng tránh** | Bảo vệ tính bí mật tài liệu nhạy cảm | Mã hóa tệp Word (`K1`), BitLocker, TLS | Người tạo tài liệu / Tâm | Đã tạo mẫu mã hóa OLE2 `D0-CF-11-E0` |
| **Phát hiện** | Nhận diện tệp nghi ngờ ngay khi ghi đĩa | Microsoft Defender Real-Time & chữ ký mới (`U1`) | Hệ thống đầu cuối / Bảo | Đạt `U1`: Defender `1.463.651.0` (`EV_U1_01`) |
| **Phát hiện** | Giám sát hành vi tiến trình Office bất thường | Process Monitor (`EXCEL.EXE`), Event Logs | Nhóm kiểm thử / Tâm | Đã cài sẵn `Procmon.exe`, chờ chạy `T0`/`T1` |
| **Khắc phục** | Cô lập máy trạm và bảo toàn chứng cứ | Ngắt mạng VMware, thu mẫu + `SHA-256` | Bảo & Tâm | Quy trình chuẩn hóa theo NIST SP 800-61r3 |
| **Khắc phục** | Đưa máy trạm về trạng thái sạch đã xác minh | Khôi phục snapshot `SNAP_BASELINE_PRE_RUN` | Đinh Gia Bảo | Đã lưu snapshot `SNAP_BASELINE_PRE_RUN`, chờ diễn tập `M3.1` |
