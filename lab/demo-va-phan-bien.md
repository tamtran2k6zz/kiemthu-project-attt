# Mã độc Macro — Kịch bản M2.5 và câu hỏi bảo vệ

**Kiểm thử xâm nhập mạng · ATTT K23A**  
GVHD ThS. Vũ Việt Dũng · SV Đinh Gia Bảo và Trần Đặng Công Tâm

**Trạng thái đã cập nhật sau phiên thực nghiệm RUN_20261219_02 (2026-12-19 18:30–18:47 +07:00).** `E1/S1` (trình duyệt ngoại tuyến), `U1` (Defender 1.463.651.0), `ISO` (`Ethernet0=Disabled/Not Present`, `SNAP_ISOLATED_CLEAN`), `T0` & `T1` (kèm nhật ký Process Monitor `EXCEL.EXE`: T0 `0` tham chiếu `VBE7` so với T1 `68` tham chiếu `VBE7`, `1.029` sự kiện lọc, `KIEMTHU!B2` trống), `K1` (`K1-A` từ chối mật khẩu sai, `K1-B` giải mã mật khẩu đúng) và `M3.1` (diễn tập khôi phục VM về `SNAP_ISOLATED_CLEAN`) đều đã có ảnh chụp/log thực tế niêm phong SHA-256 trong `MANIFEST_SHA256.txt` và tích hợp vào `bao-cao/bao-cao-tong-ket.docx`. `T2` giữ nguyên trạng thái `Chưa thực nghiệm — thiếu chữ ký VBA được phê duyệt`. Phần lời thoại dưới đây dùng khi quay video M2.5, chỉ đọc đúng dữ liệu có trên ảnh/log.

## 1. Năm lưu ý khi ghép minh chứng vào bao-cao/bao-cao-tong-ket.docx

Mẫu 3 chương chia 4–3–3 điểm, mỗi tiêu chí (TC) 1 điểm. Các số mục và bảng dưới đây theo bản tổng kết hiện có.

1. **TC1–4, Chương 1.** Giữ đúng cặp tổng quan và phân loại của email ở 1.1.1/1.1.2 (TC1/3), mạng xã hội và mẫu Office ở 1.2.1/1.2.2 (TC2/4). Ở 1.3, nối hai kênh với khâu mở tệp. Rà lại câu “chưa có ca máy ảo nào được chạy” trong bản lý thuyết vì U1 đã có ảnh.
2. **TC5 ↔ TC8, mục 2.2 ↔ 3.2.** Giữ Hình 2.2–2.3 là mô phỏng ngoại tuyến. Ghép từng dấu hiệu với cách xác minh, báo cáo và khoanh vùng người nhận. Không suy từ E1/S1 sang việc tệp thật đã được tải, có dấu nguồn Internet hoặc đã lây lan.
3. **TC6 ↔ TC9, mục 2.3.3 ↔ 3.3.** Bổ sung ảnh cô lập ở 2.1 và đối chiếu SHA-256 với Bảng 2.3. Đặt cạnh nhau ảnh T0/T1 có tên tệp, ô `KIEMTHU!B2`, cảnh báo thực tế nếu có và trích đoạn Procmon từng lượt với giờ, bộ lọc, thao tác, kết quả. Phân luồng theo chứng cứ. B2 trống riêng lẻ chưa chứng minh VBA bị chặn.
4. **TC7 ↔ TC10, mục 2.4 ↔ 3.4.** Giữ Hình 2.4 làm mốc U1. Bổ sung hai ảnh K1 tại 2.4.2 cho lần bị từ chối và lần mở được nếu đúng thực tế, cắt bỏ toàn bộ thao tác nhập. Liên hệ cập nhật nền tảng với U1 và bảo mật nội dung với K1. Chỉ nhận diện cấu trúc tệp chưa đủ kết luận K1 đạt.
5. **M3.1 và rà soát cuối.** Điền ba dòng Bảng 3.2 ở 3.3.2 bằng ảnh trước, lúc hoàn nguyên và sau xác minh, kèm người làm, giờ UTC+7 và tên snapshot thực dùng. Đồng bộ Bảng 2.1, 2.4, 3.4, kết luận và phụ lục theo từng mã lượt. Tách dự kiến `[EXP]` khỏi quan sát `[OBS-ACTUAL]`, ghi sai lệch `[DEV]` nếu có. Giữ T2 chưa thực nghiệm. Cập nhật số hình, tham chiếu, mục lục và danh mục sau khi chèn.

## 2. Kịch bản quay M2.5 · 7 phút 20 giây

**Bảo** điều hướng và thao tác. **Tâm** thuyết minh và ghi biên bản. Chữ nghiêng là chỉ dẫn quay. Dành thời gian còn lại ở mỗi cảnh để người xem đọc minh chứng. Che thông tin định danh trên ảnh và log. Dừng ghi hình, ghi âm khi nhập mật khẩu.

**Nếu chưa đủ điều kiện**, chỉ chiếu thiết kế và đọc “Ca này đang chờ thực nghiệm. Sau đây là tiêu chí nhóm sẽ kiểm tra.” Chỉ đọc kết quả có trên màn hình. Nếu khác dự kiến, giữ nguyên dấu hiệu và nói rõ điểm khác.

### 00:00–00:55 · U1 — Mốc chuẩn

*Bảo chiếu Hình 2.4, trỏ vào trạng thái Defender, bản dựng và tên snapshot. Chuyển sang ảnh cấu hình VMware thực tế.*

“Em chào thầy Dũng. Nhóm em gồm Đinh Gia Bảo và Trần Đặng Công Tâm. Chúng em muốn trả lời hai câu hỏi. Khi nhận một tài liệu bất ngờ, người dùng nên dừng ở đâu? Khi mở tệp, bằng chứng nào cho biết Office đã làm gì?

Ở U1, máy ảo chạy Windows 10 Pro 22H2, Office bản 32 bit. Defender bật bảo vệ thời gian thực, chữ ký đã cập nhật lên 1.463.651.0. Nhóm lưu mốc SNAP_BASELINE_PRE_RUN sau bước chuẩn bị. Lúc cập nhật máy còn dùng NAT. Trước khi thử mẫu, chúng em phải xác nhận đã ngắt mạng, tắt thư mục chia sẻ, clipboard và kéo thả.”

### 00:55–01:45 · E1 — Email

*Bảo mở bản cục bộ demo-email-mxh.html, chọn E1, dừng ở tệp đính kèm rồi mở phần giải thích.*

“Thầy có thể thấy một tệp đính kèm xuất hiện trong thư. Câu hỏi đầu tiên của em là mình có đang chờ tài liệu này không. Nếu nội dung không khớp công việc, em dừng mở tệp và liên hệ người gửi qua số hoặc kênh đã biết. Em giữ lại thông tin thư để báo bộ phận phụ trách. Nếu thư đến nhiều người, nhóm xử lý cần xác định ai đã nhận và ai đã mở. Hai nhóm này có mức rủi ro khác nhau.”

### 01:45–02:30 · S1 — Mạng xã hội

*Bảo chuyển sang S1, mở phần xác minh và chỉ sơ đồ chia sẻ giả lập.*

“Ở đây, tài liệu xuất hiện trong một nhóm quen thuộc. Tên tài khoản quen dễ làm mình bỏ qua việc kiểm tra. Em sẽ gọi riêng cho chủ tài khoản, ngừng chuyển tiếp và báo cáo bài đăng nếu có dấu hiệu bất thường. Hai nhánh đều dẫn tới quyết định có mở tài liệu hay không. Trong lần kiểm tra trình duyệt, nhóm ghi nhận không có yêu cầu mạng ra ngoài. Phần tiếp theo dùng các mẫu lành tính đã chuẩn bị riêng trên máy ảo.”

### 02:30–03:15 · T0 — Mẫu đối chứng

*Chỉ tiếp tục trên VM đã cô lập. Bảo đối chiếu mã băm, bắt đầu ghi Procmon cho lượt T0, mở macro-control.xlsx, chọn KIEMTHU!B2, dừng và lưu log riêng.*

“Đây là tệp đối chứng không chứa VBA. Em chọn ô B2 để thầy nhìn rõ cả địa chỉ và nội dung trên thanh công thức. Dự kiến ô này trống. Em ghi lại giá trị đang thấy và thời điểm mở tệp. Excel vẫn có thể đọc tệp và truy cập cấu hình ngay cả với bảng tính bình thường. Nhật ký T0 giúp chúng em nhận ra những thao tác nền đó khi so với T1.”

### 03:15–04:50 · T1 — Cảnh báo Office và Procmon

*Bảo ghi lượt mới với cùng bộ lọc Process Name is EXCEL.EXE. Mở macro-demo.xlsm, giữ nguyên bảo vệ, không bật nội dung. Quay thanh thông báo và B2. Dừng ghi, đặt hai log cạnh nhau và chỉ một dòng thật của mỗi lượt.*

“Mẫu này có một thủ tục lành tính phải gọi thủ công. Nếu được gọi hợp lệ, thủ tục sẽ ghi MACRO_DEMO_OK vào B2. Mở tệp không tự gọi thủ tục. Vì thế, ngay cả khi ô vẫn trống, chúng em chưa thể kết luận rằng Office đã chặn macro.

Bây giờ em đối chiếu thông báo của Excel với cấu hình VBAWarnings bằng 2. Em xin đọc đúng nội dung trên màn hình.”

*Nếu không thấy cảnh báo, thay câu cuối bằng “Trong lượt này nhóm chưa quan sát thấy thanh cảnh báo.” Dừng vài giây ở ảnh Excel rồi chuyển sang Procmon.*

“Ở hai lượt, em lần theo thời điểm mở đúng tệp, đọc tên thao tác và cột kết quả. Một dòng đọc tệp thành công chỉ cho biết Excel đọc được tệp. Procmon giúp đối chiếu hoạt động của tiến trình trong khoảng đã ghi. Để nhận xét về VBA, chúng em còn cần chính sách, cảnh báo và trình tự thao tác. Ca T2 vẫn thiếu chữ ký được phê duyệt nên nhóm dừng ở đây và giữ nguyên cấu hình.”

### 04:50–05:50 · K1 — Kiểm soát quyền đọc

*Bảo dùng cùng tệp tai-lieu-gia-lap-k1.docx cho hai lượt trong Word. Tạm dừng quay mỗi lần nhập. Chỉ ghép màn hình phản hồi lần sai và kết quả lần đúng, có nhãn riêng.*

“Ở K1, câu hỏi chuyển sang việc ai đọc được nội dung. Cả hai lượt đều dùng một tài liệu chứa dữ liệu giả. Lần đầu chúng em thử thông tin mở tệp không đúng. Thầy có thể đối chiếu phản hồi của Word và xem nội dung có bị lộ hay không. Lần hai chúng em dùng thông tin đúng và kiểm tra phần văn bản hiển thị.

Tiêu chí đạt là lần sai bị từ chối và lần đúng hiển thị nguyên vẹn dữ liệu giả. Kết quả này chỉ đánh giá quyền đọc tệp. Chính sách thực thi VBA vẫn phải kiểm tra riêng ở Excel.”

### 05:50–07:20 · M3.1 — Khôi phục và kiểm tra lại

*Bảo chiếu hiện trạng trước khôi phục. Xác nhận ảnh, log và mã băm đã được bảo toàn ngoài phần sẽ hoàn nguyên. Quay tên snapshot và thao tác hoàn nguyên. Có thể cắt thời gian chờ, giữ mốc giờ thật. Tâm đối chiếu Bảng 3.2.*

“Đây là diễn tập khôi phục. Nếu chỉ thấy cảnh báo và chưa bật nội dung, chúng em đóng tệp, lưu bằng chứng và báo cáo. Nếu có căn cứ nghi đã thực thi, ưu tiên cô lập máy và bảo toàn nhật ký. Trước khi quay về snapshot, nhóm kiểm tra xem bằng chứng có còn truy xuất được sau khi hoàn nguyên hay không.

Bảo đang chỉ vào mốc khôi phục đã chọn. Khi máy trở lại, chúng em kiểm tra lại kết nối mạng vì mốc U1 từng dùng NAT. Tiếp theo, em đối chiếu bảo vệ thời gian thực của Defender, bản vá, VBAWarnings bằng 2, AccessVBOM bằng 0 và tình trạng tệp thử trong vùng làm việc với mốc ban đầu.”

*Đọc giá trị thật, nêu mục còn lệch nếu có. Giữ hình trước và sau cạnh nhau.*

“Chúng em chỉ xác nhận những mục đã kiểm tra. Qua ba tình huống, nhóm đề xuất xác minh nguồn trước khi mở, giữ chính sách Office khi kiểm tra và bảo toàn chứng cứ trước khi khôi phục. Em cảm ơn thầy.”

## 3. Mười câu hỏi phản biện và gợi ý trả lời

1. **Vì sao đề tài mã độc lại dùng macro lành tính?** Mục tiêu là quan sát quyết định của Office trong điều kiện kiểm soát được. Mẫu chỉ ghi một dấu hiệu vào B2 khi được gọi thủ công. Thí nghiệm chưa đo khả năng phát hiện mã độc thật.
2. **E1 và S1 khác nhau ở đâu nếu cuối cùng đều mở bằng Office?** Email cần kiểm tra ngữ cảnh thư và tệp đính kèm. Mạng xã hội cần xác minh chủ tài khoản và phạm vi chia sẻ. Cả hai đều cần một kênh xác minh độc lập.
3. **U1 dùng NAT có mâu thuẫn với yêu cầu cô lập không?** NAT chỉ phục vụ chuẩn bị và cập nhật. Trước lượt thử phải xác minh ngắt mạng và tắt các kênh chia sẻ ở VMware. Thiếu bằng chứng này thì giữ trạng thái chờ.
4. **Tại sao cần T0?** T0 cho biết giá trị B2 và hoạt động nền khi Excel mở tệp không VBA. Hai định dạng khác nhau nên không thể quy mọi khác biệt trong log cho macro.
5. **B2 trống có chứng minh T1 bị chặn không?** Chưa đủ. Thủ tục không tự chạy. Phải đối chiếu thông báo, chính sách và thao tác. Nếu chỉ thấy B2 trống, chỉ kết luận chưa thấy dấu hiệu ghi ô.
6. **Có thể nói T1 bị chặn do nguồn Internet không?** Chỉ khi có bằng chứng về dấu nguồn Internet và phản hồi tương ứng của Office. Mẫu cục bộ cùng cấu hình VBAWarnings bằng 2 chưa chứng minh điều đó.
7. **Procmon báo SUCCESS thì macro đã chạy chưa?** SUCCESS gắn với thao tác trên chính dòng đó. Ví dụ, đọc tệp thành công xác nhận việc đọc. Bộ lọc và thời gian thu cũng giới hạn phạm vi kết luận.
8. **Vì sao không bật nội dung để hoàn thành T2?** T2 cần chữ ký VBA hợp lệ và nhà phát hành đã được phê duyệt. Bật thủ công để bỏ qua cảnh báo sẽ thay đổi điều kiện kiểm thử và làm mất giá trị đối chứng.
9. **Tệp K1 có cấu trúc OLE2 đã đủ chứng minh bảo mật chưa?** Chưa. Cần quan sát Word từ chối lần sai và hiển thị đúng dữ liệu giả ở lần đúng. Phép thử không đánh giá độ mạnh mật khẩu hay khả năng chặn VBA.
10. **Sau khi hoàn nguyên, dựa vào đâu để kết thúc diễn tập?** Kiểm tra bằng chứng còn đọc được, đối chiếu mạng, Defender, bản vá, chính sách và vùng làm việc với mốc chuẩn. Ghi sai lệch cùng bài học phòng ngừa. Chỉ riêng thông báo hoàn nguyên thành công chưa đủ.
