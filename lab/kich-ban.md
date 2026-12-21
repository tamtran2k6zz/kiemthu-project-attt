# Kịch bản và phương pháp thực nghiệm lần 2

## 1. Bối cảnh kế thừa và định vị phương pháp luận thực nghiệm lần 2

Lần 2 gồm mô phỏng cách tiếp nhận tài liệu qua email và mạng xã hội, đối chiếu hành vi Office trước chính sách macro, xác minh lớp phòng vệ nền tảng và mã hóa dữ liệu. E1 và S1 chạy ngoại tuyến. T0–T2, U1 và K1 là các ca chờ quan sát trên máy ảo.

## 2. Hệ quy chiếu ký hiệu và nguyên tắc chống suy diễn sai trong kiểm thử

Một trong những sai lầm phương pháp luận phổ biến nhất trong các bài thực hành an toàn thông tin sinh viên là sự nhập nhằng giữa giả định kịch bản, kết quả kỳ vọng theo tài liệu kỹ thuật của nhà sản xuất và dữ liệu thực sự thu thập được từ môi trường chạy thử. Sự lẫn lộn này không chỉ làm giảm giá trị khoa học của báo cáo mà còn dễ dẫn đến các kết luận sai lệch về hiệu quả của cơ chế phòng vệ. Để triệt tiêu rủi ro đó ngay từ khâu thiết kế, nghiên cứu áp dụng một hệ quy chiếu ký hiệu bắt buộc xuyên suốt toàn bộ quy trình chuẩn bị, vận hành và lập biên bản thực nghiệm.

| Mã ký hiệu | Tên phân loại học thuật | Bản chất thông tin và phạm vi sử dụng | Quy tắc ghi chép trong báo cáo khi chưa chạy và sau khi chạy máy ảo |
| :--- | :--- | :--- | :--- |
| `[SIM]` | Tình huống mô phỏng có nhãn | Bối cảnh giả lập ngoại tuyến được thiết lập chủ đích trong phòng thí nghiệm nhằm đại diện cho một điều kiện vận hành thực tế mà không phát sinh lưu lượng mạng hay tác nhân độc hại thật. | Ghi rõ các tham số thiết lập, nhãn nhận diện học thuật trên tệp và thư mục; tuyệt đối không dùng câu chữ gây hiểu nhầm thành sự cố tấn công thực tế. |
| `[EXP]` | Kết quả dự kiến theo lý thuyết | Phản ứng kỳ vọng của hệ điều hành, ứng dụng Office hoặc công cụ bảo mật dựa trên tài liệu kiến trúc của Microsoft và cấu hình chính sách đã xác lập trước giờ chạy. | Giữ nguyên trong suốt quá trình thực nghiệm để làm mốc quy chiếu; không được sửa lại `[EXP]` sau khi chạy chỉ để khớp với kết quả thực tế. |
| `[OBS-PENDING]` | Trạng thái chờ quan sát thực nghiệm | Ký hiệu giữ chỗ bắt buộc tại giai đoạn thiết kế phương pháp khi chưa có bất kỳ ca máy ảo nào được thực thi. | Phải hiện diện tại mọi ô biên bản kết quả trước khi chạy thực nghiệm; nghiêm cấm điền sẵn số liệu giả định, mã sự kiện bịa đặt hay ảnh chụp chế tác. |
| `[OBS-ACTUAL]` | Quan sát thực nghiệm đã xác thực | Hiện tượng giao diện, giá trị ô dữ liệu, trạng thái chính sách hoặc bản ghi hệ thống thực sự xuất hiện trên máy ảo trong phiên chạy chính thức. | Chỉ được chuyển từ `[OBS-PENDING]` sang `[OBS-ACTUAL]` khi có tệp minh chứng gốc đi kèm mã băm toàn vẹn và dấu thời gian của phiên chạy máy ảo. |
| `[DEV]` | Độ lệch thực nghiệm | Sự khác biệt có ý nghĩa giữa `[EXP]` và `[OBS-ACTUAL]` phát sinh do thiếu điều kiện tiên quyết, khác biệt phiên bản phần mềm hoặc lỗi cấu hình chính sách. | Phải được phân tích nguyên nhân gốc rễ độc lập, không tự ý bỏ qua hoặc che giấu để làm đẹp số liệu báo cáo. |

Bên cạnh hệ thống ký hiệu trên, phương pháp thực nghiệm thiết lập nguyên tắc cốt lõi về chống suy diễn quá mức trong kiểm thử: **tuyệt đối không suy ra sự kiện mã đã thực thi chỉ từ sự hiện diện của tệp trên ổ đĩa hoặc từ sự xuất hiện của thanh cảnh báo bảo mật trên giao diện người dùng**. Trong kiến trúc Microsoft Office hiện đại, việc một tệp bảng tính có phần mở rộng hỗ trợ macro tồn tại trong thư mục tải xuống và có thể mở lên để xem nội dung các ô dữ liệu tĩnh chỉ chứng minh rằng trình phân tích cấu trúc tài liệu (document parser) đã đọc thành công phần nội dung hiển thị, hoàn toàn không đồng nghĩa với việc môi trường thực thi VBA đã nạp và chạy dự án macro bên trong. Tương tự, khi thanh thông báo màu vàng hoặc màu hồng xuất hiện dưới thanh công cụ Ribbon với thông điệp chặn macro, dấu hiệu đó chỉ xác nhận rằng lớp kiểm soát chính sách đã phát hiện sự tồn tại của thành phần mã trong cấu trúc tệp và áp đặt trạng thái chặn, chứ không chứng minh mã bên trong có hành vi độc hại hay đã từng chạy một lệnh nào.

Ngược lại, trong phạm vi thực nghiệm phòng vệ này, sự kiện thực thi hợp lệ của mẫu thử có ký số tại kịch bản T2 chỉ được công nhận khi và chỉ khi người kiểm thử thực hiện thao tác gọi thủ công theo đúng quy trình và quan sát thấy sự thay đổi trạng thái xác định trước: chuỗi ký tự xác nhận `MACRO_DEMO_OK` xuất hiện chính xác tại địa chỉ ô `KIEMTHU!B2` từ trạng thái rỗng ban đầu. Mọi suy luận vượt quá bằng chứng trực tiếp này đều bị coi là vi phạm kỷ luật phương pháp luận kiểm thử.

## 3. Môi trường và biến kiểm soát

Sử dụng máy ảo Windows 10 x64 (`Windows 10 Pro 22H2`, Build `19045.2965`, cập nhật đồng bộ theo môi trường VMware thực tế thay cho giả định Windows 11 ban đầu) với Excel và Word desktop (`16.0.20326.20318`, x86). Hoàn tất cập nhật Windows, Office và antivirus trên VM sạch. Sau U1, ngắt mạng và tắt thư mục chia sẻ, kéo thả cùng clipboard dùng chung trước khi mở mẫu. Lưu snapshot với chính sách chặn và, nếu có, snapshot riêng cho cấu hình chữ ký đã được phê duyệt. Ghi phiên bản, tên snapshot, tài khoản thử và giờ UTC+7. Dùng bản sao nguyên trạng của mẫu cho từng lượt.

Chuẩn bị bảng tính đối chứng `macro-control.xlsx`, mẫu lành tính `macro-demo.xlsm` và tài liệu Word riêng chứa dữ liệu giả cho K1. Hai bảng tính cùng có trang `KIEMTHU` với B2 ban đầu để trống. Mẫu .xlsm chỉ có một thao tác được gọi thủ công để ghi chuỗi thử nghiệm vào ô này. E1 và S1 là hai màn hình HTML ngoại tuyến, dùng tên tệp giả dạng chữ.

| Biến | Cách kiểm soát | Cách đọc kết quả |
| --- | --- | --- |
| Bản dựng, tài khoản và bố cục mẫu | Giữ cố định cho T0 và T1 | So sánh phản ứng của Excel với hai loại tệp |
| Bản tệp, ô B2 và bản dựng Excel | Dùng cùng bản đã ký cho T1 và T2 nếu điều kiện cho phép | Quan sát theo cấu hình chính sách với cùng tệp |
| Kênh tiếp nhận | Thay đổi bối cảnh trong E1 và S1 | So sánh dấu hiệu và cách xử lý ở hai mô hình |
| Mật khẩu đầu vào | Thử một lượt sai và một lượt đúng trên cùng bản K1 | Kiểm tra điều kiện mở tệp Word đã mã hóa |
| Trạng thái trả về | Ghi cấu hình, B2, phản hồi Word, trạng thái Defender và phiên bản | Diễn giải trong phạm vi điều kiện đã lưu |

Nếu T1 và T2 dùng hai tệp hoặc hai bản dựng khác nhau, ghi rõ các điều kiện riêng. Khi đó cần thêm lượt kiểm soát để quy kết một khác biệt cho một yếu tố duy nhất. Với môi trường thiếu nhà phát hành được phê duyệt, vẫn có thể tiến hành T0 và T1. Ghi T2 là **thiếu điều kiện**.

## 4. Hai mô phỏng ngoại tuyến E1 và S1

Mở [demo email và mạng xã hội](demo-email-mxh.html) bằng trình duyệt. Người trình bày chuyển giữa hai nhánh bằng liên kết nội bộ và mở các mục phân tích bằng chuột hoặc bàn phím. Mỗi nhánh thể hiện một bối cảnh tiếp nhận, một quyết định xác minh và điểm hội tụ tại Office. Các ca Excel trên VM được thiết kế riêng.

### 4.1. E1 — Email

Màn hình mô phỏng chứa nguồn và người nhận hư cấu cùng tên tệp đính kèm dạng chữ. Người xem xác định ba dấu hiệu gồm tệp đến ngoài dự kiến, định dạng hỗ trợ macro và nhu cầu trao đổi tài liệu chưa được xác nhận. Người nhận có thể lưu thông tin nhận dạng thư để báo cho người phụ trách và xác minh qua danh bạ hoặc kênh đã biết. Minh chứng của E1 là ảnh mô hình và việc điều hướng đến đúng phần giải thích.

### 4.2. S1 — Mạng xã hội

Màn hình mô phỏng biểu diễn mục chia sẻ tài liệu trong nhóm, với thành viên và đường dẫn dạng chữ hư cấu. Người xem xác định rằng việc chia sẻ khác thường từ tài khoản quen thuộc vẫn cần xác minh ngoài kênh. Cơ chế báo cáo của nền tảng và việc liên hệ trực tiếp với chủ tài khoản là hai hành động phù hợp trong tình huống giả định. Sơ đồ chia sẻ lại chỉ ra khả năng tăng số người tiếp xúc với tài liệu chưa kiểm chứng.

### 4.3. Quan hệ giữa trình chiếu và thực nghiệm Office

E1 và S1 trình bày lớp tiếp nhận. Trang HTML chỉ có dữ liệu mô phỏng, còn hành vi Protected View, dấu nguồn gốc và quyết định chặn VBA thuộc về môi trường Office. Hành vi đó phụ thuộc nguồn tệp, ứng dụng lưu, bản dựng và cấu hình chính sách [1]. Ca T1 đánh giá cấu hình chặn đối với một mẫu cục bộ và giữ nguyên trạng thái bảo vệ trong lượt thử.

## 5. Ca đối chứng và kiểm soát macro T0–T2

### 5.1. T0 — Đối chứng bảng tính

Khôi phục snapshot chặn và mở `macro-control.xlsx`. Xác nhận Excel hiển thị đúng trang `KIEMTHU` và B2 trống. Ghi thời điểm, phiên bản, tên tệp, SHA-256 và tình trạng giao diện. Ca này xác lập môi trường đọc được bảng tính đối chứng và quan sát được ô đích. Những thuộc tính bảo mật khác của định dạng nằm ngoài kết luận của phép thử VBA này.

### 5.2. T1 — Chính sách chặn mẫu VBA

Khôi phục cùng snapshot, mở `macro-demo.xlsm` và giữ trạng thái chặn. Ghi B2 và nội dung thông báo nếu xuất hiện. Đối chiếu với cấu hình đã lưu. Khi không có thông báo, ghi kết quả đó cùng chính sách và bản dựng đã dùng. B2 trống phù hợp với kỳ vọng mẫu chưa ghi giá trị. Một ảnh B2 trống cần đi cùng thông tin chính sách và trình tự thao tác để có thể giải thích ca thử [13].

### 5.3. T2 — Mẫu ký được phép theo chính sách

Thực hiện khi VM đã có sẵn cấu hình chữ ký và nhà phát hành được phê duyệt. Ưu tiên cùng mẫu ký cho T1 và T2 để so sánh chính sách. Mở bản nguyên trạng, ghi B2 trống rồi gọi thủ công thủ tục lành tính. Ghi ảnh trước và sau, thời gian, cấu hình và SHA-256 của bản đầu vào. Kết quả dự kiến là `KIEMTHU!B2` đổi thành `MACRO_DEMO_OK`. Nếu còn thiếu chữ ký hợp lệ hoặc chính sách vẫn chặn mẫu, giữ cấu hình phòng vệ và ghi đúng yếu tố còn thiếu [1], [13].

Kết quả quan sát của T2 chỉ nói về mẫu, điều kiện nhà phát hành và VM đã thử. Đánh giá tin cậy của macro nghiệp vụ cần bao gồm chủ sở hữu, tính toàn vẹn và mục đích sử dụng trong quản trị thực tế.

## 6. Xác minh phòng vệ U1 và mã hóa Word K1

### 6.1. U1 — Antivirus và cập nhật

1. Kiểm tra trạng thái bảo vệ thời gian thực và cơ sở nhận diện trên Windows Security. Nếu dùng công cụ khác theo quy định phòng lab, ghi tên sản phẩm được phê duyệt và trạng thái hệ thống bảo vệ.
2. Kiểm tra cập nhật cho phiên bản Windows và kênh Office đang dùng. Dùng kênh chính thức tại bước VM sạch, khởi động lại khi được yêu cầu và ghi bản dựng sau cập nhật.
3. Lấy minh chứng từ Windows Security, lịch sử Windows Update và thông tin bản dựng Office. Ghi mã KB nếu có, ngày cập nhật cơ sở nhận diện và thời điểm chụp.
4. Kiểm tra trạng thái cô lập trước khi chạy mẫu. Nếu dùng snapshot cũ, đối chiếu thời điểm cập nhật với giờ thực hiện. Khi có kết quả quét mẫu, ghi rõ phạm vi, công cụ và thời điểm. U1 mô tả nền tảng phòng vệ và mức cập nhật tại thời điểm thử [6], [7], [8].

### 6.2. K1 — Tệp Word mã hóa bằng mật khẩu

Tạo tệp `tai-lieu-gia-lap-k1.docx` với nhãn dữ liệu giả và một đoạn hoặc bảng nội dung đối chiếu. Trong Word desktop, chọn **File → Info → Protect Document → Encrypt with Password**, đặt mật khẩu thử nghiệm, lưu và đóng tệp. Mở lại với mật khẩu sai và với mật khẩu đúng. Ghi thông báo từ chối, ảnh nội dung giả sau khi mở được và thời điểm thực hiện. Giữ mật khẩu tách khỏi báo cáo và ảnh [9].

K1 kiểm tra quyền mở tài liệu ở cấp tệp trong điều kiện thử. Chữ ký số hỗ trợ đánh giá nguồn và tính toàn vẹn của thành phần đã ký. BitLocker bảo vệ dữ liệu lưu trên thiết bị, TLS bảo vệ đường truyền trong phạm vi triển khai. Quyền chạy VBA tiếp tục do Office đánh giá. Mỗi lớp bảo vệ có mục tiêu và bằng chứng xác minh riêng [1], [9], [10], [11].

## 7. Xử lý sai lệch và giữ bằng chứng

Nếu E1 và S1 không mở được qua liên kết nội bộ, kiểm tra đường dẫn tệp HTML và điều hướng bằng bàn phím. Ghi lỗi trình bày của mô hình riêng với kết quả Office. Nếu ở kích thước màn hình khác nhau có phần nội dung khó đọc, lưu kích thước và ảnh để đối chiếu.

Nếu T0 không mở được, kiểm tra lại đường dẫn, phiên bản và trạng thái bản sao trước khi thử tiếp. Khi T1 có cảnh báo khác dự kiến hoặc B2 khác giá trị ban đầu, giữ bằng chứng và đối chiếu bản dựng, chính sách cùng trạng thái mẫu. Khi T2 chưa chạy, xác định cấu hình chữ ký có đáp ứng điều kiện đã phê duyệt hay chưa và ghi phần còn thiếu.

Nếu U1 ghi nhận cơ sở nhận diện cũ, lưu ngày nhận diện đang có và giờ kiểm tra để xác định chênh lệch. Nếu K1 mở mà không hỏi mật khẩu, xác minh đúng bản đã mã hóa và trình tự đóng/mở tài liệu. Trong mọi trường hợp, giữ nguyên kết quả quan sát và chỉ bổ sung diễn giải khi có đủ căn cứ.

## 8. Ma trận đọc kết quả

| Dữ kiện | Ca | Diễn giải | Bằng chứng bổ sung |
| --- | --- | --- | --- |
| Hai nhánh hiện đúng dấu hiệu và điểm kiểm soát | E1, S1 | HTML ngoại tuyến trình bày được hai kênh | Tên tệp demo, trình duyệt, ảnh hiển thị |
| Excel mở bảng tính đối chứng, B2 trống | T0 | VM đọc được tệp đối chứng | Snapshot, bản dựng, SHA-256 |
| Trạng thái chặn được ghi và B2 trống | T1 | Kết quả phù hợp với điều kiện chặn đã ghi | Chính sách, cảnh báo nếu có |
| B2 đổi sau khi gọi thủ công trong cấu hình hợp lệ | T2 | Thủ tục cục bộ đã ghi giá trị của ca thử | Ảnh trước/sau, thông tin chữ ký |
| Antivirus và bản vá có trạng thái xác minh được | U1 | Cấu hình nền đã được ghi tại thời điểm kiểm tra | Phiên bản, ngày kiểm tra, lịch sử cập nhật |
| Sai bị từ chối, đúng mở được dữ liệu giả | K1 | Quyền mở tệp đã được kiểm tra theo hai đầu vào | Ảnh kết quả đã loại bỏ bí mật thử nghiệm |

## 9. Khung tiêu chí đánh giá thực nghiệm và quy trình quản trị minh chứng học thuật

Để buổi trình diễn thực nghiệm (demo) trên máy ảo và chương phân tích kết quả trong báo cáo Word tổng thể đạt độ tin cậy cao, minh bạch trước hội đồng chấm học phần và duy trì kỷ luật an toàn nghiên cứu, nhóm thực hiện áp dụng đồng thời bộ tiêu chí nghiệm thu định lượng và quy trình quản lý chuỗi minh chứng (Chain of Evidence).

### 9.1. Khung tiêu chí đánh giá chất lượng buổi trình diễn và thực nghiệm (Demo Rubric)

Nhóm dùng các tiêu chí nội bộ dưới đây để rà chất lượng trước khi trình bày.

1. **Tiêu chí An toàn và Cô lập Môi trường:** Chứng minh trực tiếp trước khi mở tệp mẫu rằng ca chạy diễn ra hoàn toàn bên trong máy ảo cô lập, kết nối mạng ngoại vi đã ngắt, ảnh chụp cơ sở `SNAP_BASELINE_PRE_RUN` tồn tại rõ ràng, và toàn bộ tệp dữ liệu sử dụng trong `E1`, `S1`, `T0`, `T1`, `T2`, `K1` đều mang nhãn mô phỏng học thuật, không chứa bất kỳ mã độc, cơ chế tự lây lan hay văn bản nhử lừa đảo nào.
2. **Tiêu chí Đầy đủ Đối chứng và Tính Tái lập:** Trình bày và ghi rõ trạng thái của chuỗi kịch bản `E1`/`S1` gắn với `T0` (đối chứng âm định dạng), `T1` (chặn chính sách mặc định) và `T2` (chạy thủ công mẫu ký số đã phê duyệt). Mọi bước chuyển giao đều thể hiện rõ trạng thái trước và sau thao tác, đặc biệt là bằng chứng ô `KIEMTHU!B2` trống trước khi gọi thủ công ở T2 và chỉ chuyển thành `MACRO_DEMO_OK` sau thao tác gọi có chủ đích, trong khi ở T0 và T1 ô `KIEMTHU!B2` tuyệt đối giữ nguyên trạng thái trống.
3. **Tiêu chí Xác minh Phòng vệ Tích hợp Công cụ Chính thống:** Hoàn thành kiểm chứng `U1` (trạng thái dịch vụ Defender, phiên bản định nghĩa, bản dựng bản vá Windows/Office và phạm vi quét thư mục mẫu nếu có) cùng hai nhánh `K1-A` (từ chối giải mã khi sai mật khẩu) và `K1-B` (khôi phục chính xác dữ liệu giả định khi đúng mật khẩu) hoàn toàn bằng các tính năng sẵn có của hệ điều hành và bộ Office.
4. **Tiêu chí Chuẩn xác trong Diễn giải Khoa học:** Phân biệt rạch ròi ba lớp thông tin `[SIM]`, `[EXP]` và `[OBS-ACTUAL]` trong lời thuyết minh cũng như văn bản báo cáo; không mắc lỗi suy diễn thực thi mã từ sự hiện diện của tệp hoặc thanh cảnh báo; giải thích mạch lạc điều kiện phụ thuộc chứng thư `Trusted Publishers` của T2 và mọi độ lệch `[DEV]` nếu phát sinh.
5. **Tiêu chí Trung thực và Toàn vẹn Minh chứng:** Không sử dụng bất kỳ hình ảnh cắt ghép, biên tập lại giao diện hay nhật ký giả lập nào; mỗi hình chụp và phiếu ghi nhận trong báo cáo Word đều truy xuất được về đúng mã phiên chạy, dấu thời gian máy ảo và danh mục mã băm tệp mẫu ban đầu.

### 9.2. Quy trình thu thập, đặt tên và niêm phong minh chứng phục vụ báo cáo trên 30 trang

Vì tại thời điểm hoàn tất bản thiết kế phương pháp này **chưa có ca máy ảo nào được chạy**, toàn bộ hệ thống lưu trữ minh chứng được quy hoạch trước dưới dạng cấu trúc hồ sơ chuẩn để khi bước vào phiên thực thi thật, người kiểm thử chỉ việc thu thập dữ liệu theo đúng khuôn mẫu mà không bỏ sót chi tiết quan trọng. Mỗi phiên chạy chính thức sẽ được gán một mã định danh duy nhất theo cú pháp `RUN_YYYYMMDD_SEQ` (ví dụ phiên chạy đầu tiên trong ngày thực nghiệm). Mọi ảnh chụp màn hình gốc toàn khung cửa sổ máy ảo (bao gồm thanh đồng hồ hệ thống ở góc màn hình để neo dấu thời gian) phải được lưu nguyên bản định dạng không nén mất chi tiết `.png` theo quy ước đặt tên chặt chẽ:

* `EV_U1_01_DEFENDER_PATCH_STATUS.png`: Minh chứng trạng thái dịch vụ bảo vệ thời gian thực, phiên bản chữ ký nhận diện, số hiệu bản dựng Office/Windows và phạm vi quét thư mục lab nếu có, trước giờ mở mẫu.
* `EV_E1_S1_02_DEMO_OFFLINE.png`: Ảnh trình duyệt chụp hai mô hình ngoại tuyến `E1` và `S1`.
* `EV_T0_03_XLSX_CONTROL_EMPTY_B2.png`: Minh chứng mở tệp đối chứng `.xlsx`, không xuất hiện cảnh báo macro và ô `KIEMTHU!B2` trống.
* `EV_T1_04_POLICY_BLOCKED_EMPTY_B2.png`: Minh chứng thanh cảnh báo chính sách khóa thực thi trên mẫu chưa tin cậy và ô `KIEMTHU!B2` tiếp tục trống.
* `EV_T2_05A_TRUSTED_PUBLISHER_PRE_CALL.png`: Minh chứng chứng thư kiểm thử nằm trong danh sách `Trusted Publishers` và trạng thái vừa mở tệp `macro-demo.xlsm` khi ô `KIEMTHU!B2` vẫn còn trống.
* `EV_T2_05B_MANUAL_CALL_MACRO_DEMO_OK.png`: Minh chứng ngay sau thao tác gọi thủ công có kiểm soát, ô `KIEMTHU!B2` hiển thị chính xác chuỗi `MACRO_DEMO_OK`.
* `EV_K1_06A_WRONG_PASSWORD_DENIED.png` và `EV_K1_06B_CORRECT_PASSWORD_DECRYPTED.png`: Bộ đôi minh chứng phản hồi từ chối giải mã khi nhập sai mật khẩu và khôi phục hoàn chỉnh bảng dữ liệu giả định khi nhập đúng mật khẩu trên Microsoft Word.

Đi kèm với bộ ảnh chụp màn hình thực tế sau khi chạy sẽ là một biên bản kiểm toán tệp văn bản thuần `MANIFEST_SHA256.txt` ghi lại mã băm SHA-256 của từng tệp mẫu đầu vào (`T0`, `T1`, `T2`, `K1`) cùng từng tệp ảnh chụp minh chứng đầu ra ngay thời điểm kết thúc phiên máy ảo. Trong cấu trúc báo cáo Word hoàn chỉnh từ ba mươi trang trở lên, chương phương pháp thực nghiệm lần thứ hai này sẽ đứng độc lập như phần thiết kế kỹ thuật và tiêu chuẩn kiểm định trước thực nghiệm; tiếp nối ngay sau đó sẽ là chương biên bản kết quả thực tế—nơi các ô `[OBS-PENDING]` được thay thế bằng dữ liệu `[OBS-ACTUAL]` trích xuất trực tiếp từ phiên chạy máy ảo cùng phân tích đối chiếu chuyên sâu, bảo đảm tính liền mạch, trung thực học thuật và chiều sâu chuyên môn cho toàn bộ công trình nghiên cứu môn Kiểm thử an toàn thông tin.