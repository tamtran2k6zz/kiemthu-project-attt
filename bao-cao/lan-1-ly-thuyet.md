# Báo cáo lần 1 — Cơ sở lý thuyết về mã độc macro

Báo cáo phân tích cơ chế ở mức khái niệm, dấu hiệu nhận biết và biện pháp phòng vệ cho hai kênh email và mạng xã hội. Các ca E1, S1, T0–T2, U1 và K1 được mô tả chi tiết trong kịch bản lần 2.

## Khái niệm và đặc điểm nhận diện của mã độc gắn với tài liệu văn phòng

Trong kiểm thử an toàn thông tin, mã độc gắn với tài liệu văn phòng được hiểu là các thành phần thực thi trái phép hoặc gây hại được lồng ghép vào quy trình xử lý tệp dữ liệu nghiệp vụ. Khác với tệp nhị phân độc lập, nhóm mối đe dọa này tồn tại ký sinh trên các định dạng tài liệu quen thuộc như bảng tính hay văn bản soạn thảo. Bản chất rủi ro không nằm ở phần nội dung tĩnh mà phát sinh khi trình đọc kích hoạt lớp kịch bản tự động đi kèm.

Đặc điểm nhận diện đầu tiên là tính phụ thuộc vào môi trường chủ. Một tập lệnh nhúng trong tài liệu không thể tự vận hành trực tiếp trên nhân hệ điều hành nếu thiếu ứng dụng văn phòng tương ứng đóng vai trò trình thông dịch. Do đó, bề mặt rủi ro gắn chặt với cấu hình chính sách của phần mềm đọc tệp và quyền hạn của tài khoản người dùng đang đăng nhập.

Đặc điểm thứ hai là sự giao thoa giữa tính năng hợp pháp và hành vi lạm dụng. Các công cụ lập trình tích hợp sẵn vốn được thiết kế để tự động hóa báo cáo, chuẩn hóa biểu mẫu và kết nối cơ sở dữ liệu nội bộ. Ranh giới giữa công cụ năng suất và tác nhân gây mất an toàn chỉ phân định thông qua mục đích tác động, nguồn gốc phát hành và sự chấp thuận có kiểm soát của tổ chức.

Đặc điểm thứ ba là tính nhạy cảm với ngữ cảnh nguồn gốc tệp. Hệ điều hành và bộ ứng dụng hiện đại phân biệt rõ tài liệu khởi tạo cục bộ với tài liệu nhận từ vùng mạng bên ngoài thông qua siêu dữ liệu vùng bảo mật [1]. Nhờ vậy, cùng một cấu trúc tệp nhưng phản ứng kiểm soát sẽ thay đổi đáng kể tùy theo kênh tiếp nhận.

Đặc điểm thứ tư là yêu cầu tương tác trong vòng đời kích hoạt. Phần lớn cơ chế phòng vệ mặc định hiện nay đặt chốt chặn trước khi cho phép mã nhúng chạy, biến quyết định xác nhận của con người hoặc chính sách chữ ký số thành điểm kiểm soát trọng tâm trong đánh giá phòng thủ.

| Thuộc tính phân tích | Tệp dữ liệu thuần túy | Tài liệu có thành phần tự động hóa |
| :--- | :--- | :--- |
| Thành phần lưu trữ | Văn bản, công thức tĩnh, định dạng | Nội dung hiển thị kèm dự án kịch bản nhúng |
| Điều kiện vận hành | Trình đọc giải mã cấu trúc hiển thị | Trình thông dịch kịch bản được chính sách cho phép |
| Trọng tâm kiểm thử | Tính toàn vẹn định dạng và phân quyền | Cơ chế chặn mặc định, chữ ký số và nhật ký kiểm soát |

## Phân loại các họ mã độc liên quan đến tài liệu trong góc nhìn phòng vệ

Việc phân loại các họ mã độc liên quan đến tài liệu giúp nhóm kiểm thử xác định đúng phạm vi mô phỏng và lựa chọn biện pháp đối phó tương xứng. Trong học thuật phòng vệ, cách tiếp cận chuẩn mực là phân nhóm theo cơ chế tồn tại và hệ quả tác động lên tài sản thông tin, thay vì đi sâu vào thủ thuật chế tạo. Mỗi họ mã độc đặt ra một yêu cầu riêng đối với kiến trúc giám sát điểm cuối.

Nhóm thứ nhất là virus macro cổ điển, hoạt động bên trong môi trường kịch bản của bộ ứng dụng văn phòng. Nhóm này gắn với lịch sử các sự cố làm biến đổi mẫu tài liệu dùng chung và gây xáo trộn quy trình trao đổi tệp trong doanh nghiệp [2]. Đối sách cốt lõi đối với nhóm này là vô hiệu hóa thực thi tự động và kiểm soát chặt danh mục nhà phát hành tin cậy.

Nhóm thứ hai là sâu phát tán qua luồng trao đổi tài liệu. Điểm khác biệt về mặt hậu quả của sâu so với virus tệp truyền thống nằm ở tốc độ gây nghẽn hạ tầng truyền thông và làm tê liệt dịch vụ thư điện tử của tổ chức trong thời gian ngắn [3]. Khi đánh giá phòng vệ, trọng tâm không chỉ đặt ở máy trạm mà còn mở rộng sang bộ lọc cổng thư và giới hạn tần suất gửi.

Nhóm thứ ba là trojan ngụy trang dưới dạng biểu mẫu nghiệp vụ. Nhóm này không tự nhân bản hàng loạt nhưng hướng tới việc đánh lừa nhận thức để chiếm quyền thao tác trong phạm vi phiên làm việc của người dùng. Kiểm thử phòng vệ trước trojan tài liệu tập trung vào hiệu lực của nhãn cảnh báo nguồn ngoài và khả năng cô lập tiến trình con của trình chống mã độc.

Nhóm thứ tư là mã độc tống tiền và mã độc đánh cắp dữ liệu sử dụng tài liệu làm điểm chạm ban đầu ở mức khái niệm. Trước nguy cơ dữ liệu bị khóa trái phép hoặc rò rỉ, bài toán phòng thủ đòi hỏi sự kết hợp đồng bộ giữa kiểm soát thực thi macro, sao lưu ngoại tuyến, cập nhật bản vá định kỳ và mã hóa bảo vệ tệp nhạy cảm.

| Họ mối đe dọa | Đặc trưng tác động chính | Lớp kiểm soát phòng vệ ưu tiên |
| :--- | :--- | :--- |
| Virus (Virus macro) | Tự gắn vào mẫu chuẩn và làm sai lệch cấu trúc tài liệu dùng chung [2] | Chính sách chặn macro, xác thực chữ ký số [1] |
| Worm (Sâu qua tài liệu) | Tự nhân bản qua danh bạ gây bão lưu lượng, gián đoạn máy chủ thư [3] | Lọc tệp đính kèm tại cổng thư, giới hạn lưu lượng |
| Trojan Horse (Trojan tài liệu) | Ngụy trang tệp nghiệp vụ để đánh lừa bật nội dung chạy tác vụ ngầm [4] | Đánh dấu nguồn Internet [1], giám sát hành vi |
| Ransomware (Mã độc tống tiền) | Dùng tài liệu làm điểm chạm ban đầu để khóa trái phép dữ liệu (khái niệm) | Chặn macro nguồn Internet, sao lưu ngoại tuyến, bản vá |
| Spyware (Phần mềm gián điệp) | Trích xuất lén lút thông tin đăng nhập và tài liệu nhạy cảm (khái niệm) | Mã hóa tệp (`K1`), phân quyền tối thiểu, Defender [6] |

## Bối cảnh lịch sử từ WM/Concept (1995) đến Melissa (1999) và bài học quản trị

Lịch sử an toàn thông tin ghi nhận sự dịch chuyển quan trọng vào giữa thập niên 1990, khi rủi ro mã độc mở rộng từ tệp thực thi hệ thống sang tài liệu văn phòng hằng ngày. Trước cột mốc này, nhiều tổ chức vẫn mặc định rằng chỉ tệp chương trình nhị phân hoặc đĩa khởi động mới mang nguy cơ mất an toàn, còn văn bản trao đổi nghiệp vụ được xem là dữ liệu thụ động.

Năm 1995, sự xuất hiện của WM/Concept đã làm thay đổi nhận thức nền tảng của ngành bảo mật phần mềm [2]. Theo tài liệu tổng kết bảo mật của Microsoft, WM/Concept là một trong các mốc sớm được ghi nhận, cho thấy môi trường macro trong trình soạn thảo văn bản có thể trở thành phương tiện lưu giữ mã không mong muốn ở quy mô rộng [2]. Dù chưa mang tải trọng phá hủy dữ liệu nặng nề, sự cố này gây xáo trộn vận hành và buộc giới quản trị phải nhìn nhận lại cấu hình mặc định của bộ công cụ văn phòng.

Đến tháng 3 năm 1999, sự cố Melissa đẩy mức độ nghiêm trọng lên tầm khủng hoảng hạ tầng liên tổ chức [3]. Theo hồ sơ công bố của Cục Điều tra Liên bang Hoa Kỳ (FBI), Melissa đã gây quá tải nghiêm trọng cho hàng loạt hệ thống máy chủ thư điện tử doanh nghiệp và cơ quan chính phủ, buộc nhiều đơn vị phải tạm ngắt kết nối thư để khôi phục dịch vụ và gánh chịu thiệt hại kinh tế lớn [3].

Sự chuyển biến chỉ trong bốn năm từ WM/Concept đến Melissa phơi bày mối liên hệ trực tiếp giữa tính năng tự động hóa văn phòng và tốc độ kết nối mạng toàn cầu. Khi thư điện tử trở thành mạch máu giao tiếp chính, một điểm yếu trong chính sách kiểm soát tài liệu cục bộ nhanh chóng khuếch đại thành rủi ro gián đoạn diện rộng ở cấp độ toàn doanh nghiệp.

Từ góc nhìn kiểm thử hiện đại, hai cột mốc lịch sử này để lại ba bài học quản trị cốt lõi. Thứ nhất, cấu hình mặc định phải ưu tiên an toàn hơn sự tiện lợi tức thời. Thứ hai, xác thực nguồn gốc tài liệu qua chữ ký số phải thay thế cho niềm tin cảm tính. Thứ ba, phòng vệ điểm cuối luôn cần phối hợp chặt chẽ với kiểm soát kênh truyền thông và quy trình ứng phó sự cố [1].

## Kiến trúc Microsoft Office, ngôn ngữ VBA và ranh giới tự động hóa hợp pháp

Microsoft Office được xây dựng không chỉ như bộ công cụ biên tập tĩnh mà còn là nền tảng tự động hóa nghiệp vụ thông qua ngôn ngữ Visual Basic for Applications (VBA). VBA cung cấp mô hình đối tượng phong phú, cho phép người phát triển thao tác trực tiếp trên ô bảng tính, đoạn văn bản, biểu mẫu nhập liệu để giải quyết các bài toán lặp lại có khối lượng lớn trong tài chính, kế toán và hành chính.

Để tách bạch rõ dữ liệu tĩnh và tài liệu có chứa kịch bản từ thế hệ định dạng Open XML, kiến trúc Office phân chia phần mở rộng tệp theo khả năng lưu trữ mã. Chẳng hạn, định dạng `.xlsx` hoặc `.docx` tiêu chuẩn hoàn toàn không lưu dự án VBA; mọi thành phần kịch bản nếu muốn duy trì phải đặt trong các định dạng chuyên biệt như `.xlsm` hoặc `.docm`. Sự phân tách kiến trúc này tạo cơ sở kỹ thuật đầu tiên cho phép hệ thống kiểm thử thiết lập mẫu đối chứng sạch như kịch bản `T0`.

Bên cạnh định dạng tệp, lớp bảo vệ trung tâm của Office nằm ở Trust Center và cơ chế nhận diện dấu vết nguồn gốc Mark of the Web (MotW) [1]. Khi một tệp được tải xuống từ vùng mạng không tin cậy như hộp thư bên ngoài hoặc nền tảng mạng xã hội, hệ điều hành gắn thuộc tính vùng bảo mật để Office kích hoạt chế độ xem được bảo vệ và chặn macro từ Internet theo mặc định [1].

Trong môi trường doanh nghiệp có nhu cầu vận hành VBA hợp pháp, ranh giới an toàn được thiết lập thông qua chữ ký số mã nguồn và danh sách nhà phát hành được phê duyệt (Trusted Publishers) [1]. Thay vì mở khóa toàn bộ macro cho người dùng cuối, quản trị viên áp đặt chính sách chỉ cho phép thực thi khi dự án VBA có chữ ký hợp lệ từ chứng thư đã được tổ chức thẩm định trước.

Cách tiếp cận dựa trên chính sách này tạo nên sự cân bằng giữa hiệu suất công việc và kiểm soát rủi ro. Trong thiết kế mô phỏng phòng vệ ngoại tuyến, nó lý giải vì sao mẫu lành tính không ký (`T1`) dự kiến bị chặn, trong khi mẫu lành tính đã ký (`T2`) vẫn phụ thuộc chặt chẽ vào điều kiện nhà phát hành được phê duyệt trước khi có thể gọi thủ công để ghi giá trị kiểm chứng `MACRO_DEMO_OK` tại ô `KIEMTHU!B2`.

| Định dạng / Trạng thái tệp | Khả năng chứa dự án VBA | Hành vi kiểm soát dự kiến theo chính sách chuẩn |
| :--- | :--- | :--- |
| `.xlsx` / `.docx` đối chứng (`T0`) | Không hỗ trợ lưu trữ VBA | Mở dưới dạng dữ liệu thuần, không phát sinh thực thi macro |
| Tệp có macro nguồn ngoài chưa ký (`T1`) | Có chứa dự án VBA | Bị chặn theo chính sách mặc định đối với nguồn Internet [1] |
| Tệp có macro đã ký số (`T2`) | Có chứa dự án VBA kèm chữ ký | Chỉ cho phép khi chứng thư thuộc nhà phát hành được phê duyệt |

## Chuỗi khái niệm từ tiếp nhận tài liệu đến tác động hệ thống trong mô hình phòng thủ

Để đánh giá toàn diện năng lực bảo vệ của máy trạm mà không chạm vào kỹ thuật tấn công, môn Kiểm thử an toàn thông tin mô hình hóa đường đi của tài liệu dưới dạng một chuỗi khái niệm gồm các trạm kiểm soát nối tiếp. Mỗi trạm đóng vai trò một bộ lọc độc lập; nếu một trạm chặn thành công, chuỗi rủi ro bị cắt đứt trước khi bất kỳ thay đổi không mong muốn nào chạm tới tài nguyên hệ thống.

Giai đoạn đầu tiên của chuỗi là kênh tiếp nhận tệp từ môi trường bên ngoài, tiêu biểu là kênh thư điện tử (tương ứng ngữ cảnh mô phỏng `E1`) và kênh nhắn tin hoặc chia sẻ qua mạng xã hội (ngữ cảnh mô phỏng `S1`). Dù khác biệt về giao thức ứng dụng và giao diện người dùng, cả hai kênh đều đưa một tệp từ vùng mạng ngoài đi vào vùng lưu trữ cục bộ, kéo theo yêu cầu gắn nhãn nguồn gốc nhất quán [1].

Giai đoạn thứ hai là kiểm tra tĩnh ngay khi tệp vừa ghi xuống đĩa và trước thời điểm mở ứng dụng. Tại bước này, dịch vụ chống mã độc tích hợp như Microsoft Defender cùng cơ sở chữ ký cập nhật và nền tảng bản vá hệ điều hành (được rà soát trong ca xác minh `U1`) đảm nhiệm vai trò rà quét tệp cũng như giảm thiểu các lỗ hổng xử lý định dạng trong trình đọc.

Giai đoạn thứ ba là cổng kiểm soát chính sách của ứng dụng Office khi tệp được mở. Đây là nơi chế độ Protected View và quy tắc chặn macro nguồn Internet của Microsoft phát huy tác dụng trực tiếp [1]. Hệ thống đối chiếu siêu dữ liệu vùng mạng, trạng thái chữ ký số của dự án VBA và cấu hình Group Policy hoặc Trust Center để quyết định khóa hoàn toàn hay hiển thị trạng thái kiểm soát.

Giai đoạn thứ tư là ranh giới thực thi kịch bản và phạm vi tác động. Chỉ khi vượt qua đầy đủ các điều kiện chính sách hợp lệ và có thao tác kích hoạt được phép, trình thông dịch VBA mới thực thi lệnh trong phạm vi quyền của phiên người dùng hiện tại. Việc nhận thức rõ bốn giai đoạn này giúp kiểm thử viên bố trí chốt chặn đa lớp thay vì phụ thuộc đơn lẻ vào sự cảnh giác của cá nhân.

## Phân tích tác hại theo tam giác bảo mật CIA (Bảo mật, Toàn vẹn, Sẵn sàng)

Tam giác bảo mật CIA gồm Tính bảo mật (Confidentiality), Tính toàn vẹn (Integrity) và Tính sẵn sàng (Availability) cung cấp khung tham chiếu chuẩn mực để lượng hóa hậu quả của rủi ro mã độc tài liệu. Việc phân tách tác hại theo ba trục giúp báo cáo kiểm thử tránh mô tả chung chung, đồng thời gắn kết trực tiếp từng nguy cơ với nhóm biện pháp phòng vệ kỹ thuật tương ứng.

Trên trục Tính bảo mật, rủi ro trọng yếu là sự lộ lọt thông tin nhạy cảm lưu trữ trong chính tài liệu hoặc trong thư mục làm việc của người dùng. Khi một môi trường xử lý tài liệu thiếu kiểm soát truy cập, dữ liệu nghiệp vụ nội bộ có nguy cơ bị đọc trái phép. Đây cũng là lý do biện pháp mã hóa tài liệu bằng mật khẩu mạnh trong Word (như ca thử nghiệm phòng vệ `K1` với dữ liệu giả) giữ vai trò lớp bảo vệ bổ trợ khi tệp rời khỏi vùng lưu trữ an toàn.

Trên trục Tính toàn vẹn, tác hại thể hiện qua sự biến đổi trái phép nội dung văn bản, công thức tính toán hoặc cấu trúc biểu mẫu chuẩn. Lịch sử sự cố WM/Concept cho thấy ngay cả khi không xóa sổ ổ đĩa, việc tự ý chèn thành phần lạ vào mẫu tài liệu dùng chung đã làm suy giảm độ tin cậy của dữ liệu đầu ra [2]. Trong tài chính hay kiểm toán, sai lệch nhỏ về tính toàn vẹn cũng dẫn tới quyết định nghiệp vụ sai lầm.

Trên trục Tính sẵn sàng, hậu quả bộc lộ rõ nét khi tài nguyên máy trạm, tệp làm việc hoặc hạ tầng trao đổi thông tin bị gián đoạn. Trường hợp lịch sử của sâu Melissa năm 1999 là ví dụ điển hình ở quy mô tổ chức, khi lưu lượng thư tăng đột biến làm tê liệt hệ thống thư điện tử và đình trệ hoạt động giao dịch [3]. Ở cấp độ điểm cuối, sự cố khóa tệp trái phép hoặc treo ứng dụng cũng trực tiếp làm gián đoạn quy trình nghiệp vụ.

Ba mặt CIA không tách rời mà thường tác động dây chuyền lẫn nhau trong một sự cố thực tế. Một điểm yếu khởi phát từ khâu kiểm soát toàn vẹn tệp mẫu có thể kéo theo gián đoạn dịch vụ diện rộng hoặc rò rỉ dữ liệu nếu thiếu phương án sao lưu, phân tách quyền hạn và quy trình ứng phó sự cố kịp thời.

| Trục CIA | Biểu hiện rủi ro đối với tài liệu văn phòng | Biện pháp kiểm soát và giảm thiểu tương ứng |
| :--- | :--- | :--- |
| Bảo mật (C) | Truy cập hoặc trích xuất trái phép nội dung nhạy cảm | Mã hóa tài liệu (`K1`), phân quyền tối thiểu, kiểm soát kênh truyền |
| Toàn vẹn (I) | Thay đổi công thức, biểu mẫu chuẩn hoặc siêu dữ liệu | Chặn macro chưa ký (`T1`), ký số nhà phát hành tin cậy (`T2`) [1] |
| Sẵn sàng (A) | Tắc nghẽn hạ tầng thư [3], gián đoạn truy cập tệp làm việc | Cập nhật Defender và bản vá (`U1`), lọc cổng thư, sao lưu phục hồi |

## Kiểm soát sai lệch và xử lý lỗi diễn giải trong kiểm thử an toàn thông tin

Trong nghiên cứu và thực hành kiểm thử an toàn thông tin, giá trị khoa học của báo cáo phụ thuộc trực tiếp vào tính trung thực của bằng chứng và độ chính xác khi diễn giải trạng thái hệ thống. Một sai lầm phổ biến trong các bài thực hành sinh viên là đồng nhất giả định lý thuyết với kết quả thực nghiệm, hoặc suy diễn quá mức từ các dấu hiệu bề mặt trên giao diện người dùng.

Nguyên tắc phương pháp luận đầu tiên là phân tách rạch ròi ba lớp thông tin: tình huống mô phỏng, kết quả dự kiến và quan sát thật. Tình huống mô phỏng mô tả thiết kế kịch bản ngoại tuyến có gắn nhãn trong máy ảo cô lập, ví dụ các ca `E1`, `S1`, `T0`, `T1`, `T2`, `U1` và `K1`. Kết quả dự kiến là phản ứng suy ra từ tài liệu kỹ thuật [1], còn quan sát thật chỉ được ghi nhận sau khi ca kiểm thử thực sự vận hành. Khi chưa có ca máy ảo nào chạy, báo cáo bắt buộc giữ nguyên trạng thái chưa ghi nhận quan sát thực nghiệm và tuyệt đối không chế tạo ảnh chụp màn hình hay nhật ký giả.

Lỗi diễn giải nghiêm trọng thứ hai là suy ra sự thực thi mã chỉ từ sự hiện diện của tệp trên ổ đĩa. Việc một tệp `.xlsm` nằm trong thư mục tải xuống sau ngữ cảnh mô phỏng kênh email (`E1`) hay mạng xã hội (`S1`) chỉ chứng minh tệp đã được lưu trữ ở mức hệ thống tệp, hoàn toàn không đồng nghĩa với việc trình thông dịch VBA đã nạp hay chạy bất kỳ dòng lệnh nào.

Lỗi diễn giải thứ ba là nhầm lẫn giữa thông báo cảnh báo bảo mật với hành vi mã đã kích hoạt. Khi Microsoft Office hiển thị thanh thông báo chặn macro đối với tệp nguồn Internet [1], đó là bằng chứng của cơ chế phòng vệ đang ngăn chặn thực thi, không phải dấu hiệu hệ thống đã bị tác động. Ngược lại, trong ca mô phỏng `T2`, bằng chứng thực thi hợp lệ chỉ xác lập khi thỏa mãn điều kiện nhà phát hành được phê duyệt, thao tác gọi thủ công hoàn tất và ô `KIEMTHU!B2` thực sự xuất hiện chuỗi `MACRO_DEMO_OK`.

Tương tự, với các ca kiểm tra phòng vệ bổ trợ như xác minh trạng thái Defender và bản vá (`U1`) hay thử nghiệm giải mã tệp Word đúng và sai mật khẩu trên dữ liệu giả (`K1`), mọi kết luận đều phải neo vào tiêu chí đầu ra định sẵn. Việc chuẩn hóa kỷ luật diễn giải ngay từ chương lý thuyết giúp toàn bộ báo cáo kiểm thử giữ vững tính khách quan, minh bạch và chuẩn mực học thuật.

## Nhận diện dấu hiệu bất thường và xử lý tệp đính kèm trên kênh thư điện tử

Trong môi trường doanh nghiệp và học thuật, thư điện tử vẫn là phương tiện trao đổi tài liệu phổ biến nhưng tiềm ẩn nhiều rủi ro liên quan đến tệp Office chứa mã tự động [1], [4]. Quá trình nhận diện phòng vệ không dựa vào cảm tính mà bắt đầu từ việc kiểm tra ngữ cảnh nghiệp vụ, danh tính người gửi và sự nhất quán giữa miền thư điện tử với luồng công việc thực tế [4]. Khi một thông điệp yêu cầu mở tệp đính kèm ngoài quy trình chuẩn, người nhận cần coi đây là tín hiệu cảnh báo ban đầu cần xác minh độc lập.

Dấu hiệu kỹ thuật quan trọng tiếp theo nằm ở phần mở rộng và định dạng thực chất của tệp đính kèm [1]. Các định dạng hỗ trợ macro như `.docm` hoặc `.xlsm` mang khả năng chứa mã VBA, khác biệt hoàn toàn với định dạng thuần dữ liệu như `.xlsx` [1]. Tuy nhiên, sự xuất hiện của tệp có hỗ trợ macro trong hộp thư chỉ phản ánh sự hiện diện của đối tượng nghi vấn, tuyệt đối không đồng nghĩa với việc mã bên trong đã được kích hoạt hay gây tác động lên hệ thống.

Về quy trình xử lý an toàn, nguyên tắc cốt lõi là xác minh qua kênh liên lạc thứ hai đã được tin cậy trước khi tương tác với tệp lạ [4]. Người dùng không phản hồi trực tiếp trên luồng thư đáng ngờ và tuyệt đối không tự ý bật quyền chạy nội dung động khi trình ứng dụng hiển thị thanh cảnh báo bảo mật [1], [4]. Mọi thao tác kiểm tra chuyên sâu phải được chuyển giao cho bộ phận kỹ thuật trong môi trường cách ly hoàn toàn.

Trong thiết kế kiểm thử phòng vệ của học phần, tình huống mô phỏng ngoại tuyến E1 được xây dựng với nhãn nhận diện rõ ràng để đánh giá phản xạ phân loại tệp qua kênh thư điện tử mà không dùng bất kỳ nội dung nhử mồi nào. Kết quả dự kiến của ca mô phỏng là hệ thống gắn cờ nguồn bên ngoài và chặn tự động phần mã VBA ngay khi mở tệp [1]. Do các ca tương tác máy ảo ban đầu tách riêng phần trình bày ngoại tuyến, báo cáo phân tách bạch kỳ vọng lý thuyết này với dữ liệu quan sát thực nghiệm đã và sẽ thu thập ở giai đoạn sau.

Việc chuẩn hóa quy trình nhận diện và xử lý trên kênh thư điện tử giúp thiết lập chốt chặn đầu tiên trước khi tệp tiếp cận lớp thực thi của hệ điều hành [4], [6]. Thay vì phụ thuộc hoàn toàn vào phán đoán cá nhân dưới áp lực thời gian, tổ chức kết hợp quy tắc phân loại định dạng tệp với cơ chế khóa mặc định trên bộ ứng dụng văn phòng [1]. Cách tiếp cận này giảm thiểu đáng kể xác suất kích hoạt nhầm các tác vụ tự động không mong muốn trong công việc hằng ngày.

## Nhận diện rủi ro và quy trình xử lý tệp chia sẻ qua mạng xã hội

Bên cạnh thư điện tử, các nền tảng mạng xã hội và ứng dụng nhắn tin tức thời ngày càng được sử dụng nhiều để trao đổi tài liệu học tập, làm việc nhóm [5]. Đặc trưng giao tiếp nhanh, phi hình thức và dựa trên mối quan hệ quen biết khiến người dùng dễ giảm mức độ cảnh giác khi nhận liên kết lưu trữ hoặc tệp Office gửi trực tiếp qua hội thoại [5]. Bối cảnh lịch sử từ sự kiện Melissa năm 1999 từng cho thấy việc lợi dụng danh bạ quen thuộc có thể khuếch đại tốc độ phát tán và làm tê liệt hệ thống trao đổi thông tin diện rộng.

Khi tiếp nhận tệp trên mạng xã hội, bước nhận diện đầu tiên là đánh giá tính hợp lý của phiên trò chuyện và trạng thái tài khoản người gửi [5]. Một tài khoản quen biết bị chiếm quyền điều khiển vẫn có thể phát đi tệp chứa macro mà chủ sở hữu thật không hề hay biết [5]. Ngoài ra, các liên kết rút gọn hoặc kho lưu trữ trung gian thường che khuất tên tệp gốc cùng phần mở rộng `.xlsm`, `.docm`, đòi hỏi người nhận phải kiểm tra thuộc tính tệp sau khi tải về thay vì mở trực tiếp từ cửa sổ chat [1], [5].

Quy trình xử lý phòng vệ trên mạng xã hội yêu cầu tách rời hành vi tải tệp khỏi hành vi mở tệp. Khi phát hiện định dạng có khả năng mang mã thực thi hoặc nhận thấy ngữ cảnh gửi bất thường, người nhận cần ngừng thao tác mở tệp, liên hệ xác nhận với người gửi qua điện thoại hoặc gặp trực tiếp, đồng thời báo cáo sự việc thông qua công cụ an toàn của nền tảng [5]. Nếu tệp đã tải xuống ổ đĩa cục bộ, việc chưa mở hoặc đã mở nhưng bị thanh cảnh báo chặn lại cần được ghi nhận đúng bản chất là chưa xảy ra thực thi mã [1].

Đối với kế hoạch thực hành của nhóm, kịch bản mô phỏng ngoại tuyến S1 đại diện cho luồng tiếp nhận tệp từ kênh mạng xã hội vào máy ảo cô lập có gắn nhãn kiểm thử. Kết quả dự kiến là tệp mang thuộc tính tải về từ vùng Internet sẽ kích hoạt chế độ xem bảo vệ hoặc khóa macro mặc định trên ứng dụng Office [1]. Khi hoàn tất chạy thử trên máy ảo cô lập, mọi nhận định đối với S1 được đối chiếu trực tiếp với bằng chứng quan sát thật trong biên bản thực nghiệm.

Thiết lập thói quen kiểm chứng đa kênh đối với tệp chia sẻ qua mạng xã hội giúp bù đắp khoảng trống kiểm soát ngoài phạm vi cổng thư doanh nghiệp [4], [5]. Khi người dùng hiểu rõ ranh giới giữa tệp dữ liệu thông thường và tệp chứa kịch bản tự động, rủi ro từ thói quen tương tác vội vàng trên môi trường số sẽ được kiềm chế hiệu quả [1], [5].

## So sánh bề mặt rủi ro và năng lực kiểm soát giữa thư điện tử và mạng xã hội

Mặc dù cùng đóng vai trò là kênh chuyển giao tệp tới thiết bị đầu cuối, thư điện tử và mạng xã hội sở hữu kiến trúc truyền tải cũng như khả năng áp đặt chính sách an ninh rất khác nhau [4], [5]. Trên kênh thư điện tử tổ chức, quản trị viên có thể triển khai bộ lọc tệp đính kèm, kiểm tra danh tiếng miền gửi và loại bỏ sớm các định dạng macro không cần thiết tại máy chủ trung tâm [1], [4]. Ngược lại, lưu lượng mạng xã hội thường đi qua kết nối mã hóa TLS trực tiếp từ dịch vụ đám mây bên thứ ba tới trình duyệt người dùng, làm giảm khả năng bóc tách tệp ở lớp mạng biên [5], [11].

| Tiêu chí đối chiếu | Kênh thư điện tử (Mô phỏng E1) | Kênh mạng xã hội (Mô phỏng S1) |
| :--- | :--- | :--- |
| Khả năng lọc tại cổng mạng | Cao, kiểm soát theo định dạng và chính sách miền [4] | Hạn chế do phụ thuộc nền tảng bên ngoài và mã hóa TLS [5], [11] |
| Ngữ cảnh tin cậy của người nhận | Gắn với quy trình công việc, chữ ký và địa chỉ miền [4] | Dựa vào tài khoản cá nhân, hội thoại tức thời tốc độ cao [5] |
| Dấu vết siêu dữ liệu tệp | Lưu giữ tiêu đề thư, đường đi máy chủ và tên tệp rõ ràng | Dễ bị che khuất qua liên kết chia sẻ hoặc kho lưu trữ trung gian |
| Điểm chặn phòng vệ đồng nhất | Mark of the Web, Trust Center và Microsoft Defender tại máy trạm [1], [6] | Mark of the Web, Trust Center và Microsoft Defender tại máy trạm [1], [6] |

Về mặt tâm lý và hành vi tiếp nhận, thư điện tử thường tạo ra khoảng trễ nhất định để người đọc rà soát tiêu đề, người gửi và nội dung trước khi tải tệp [4]. Trong khi đó, giao diện trò chuyện trực tuyến thúc đẩy phản xạ tương tác gần như tức thời, khiến bước kiểm tra phần mở rộng tệp dễ bị bỏ qua [5]. Sự khác biệt này đòi hỏi chương trình đào tạo nhận thức an toàn thông tin phải xây dựng tình huống phân tích riêng cho từng kênh thay vì áp dụng một khuôn mẫu duy nhất.

Xét ở lớp bảo vệ đường truyền, giao thức TLS đảm bảo tính bí mật và toàn vẹn dữ liệu khi di chuyển giữa máy chủ dịch vụ và máy khách, ngăn chặn hành vi nghe lén hoặc chèn sửa gói tin trên mạng [11]. Tuy nhiên, cần nhận thức rõ rằng TLS không đánh giá bản chất an toàn của tệp được truyền tải; một tệp chứa macro rủi ro đi qua kênh HTTPS hợp lệ vẫn giữ nguyên cấu trúc khi lưu xuống đĩa cứng [1], [11]. Do đó, phòng vệ đầu cuối đóng vai trò quyết định ở cả hai kịch bản E1 và S1 [1], [6].

Điểm hội tụ quan trọng nhất giữa hai kênh là cơ chế gắn nhãn nguồn gốc tệp tải từ Internet của hệ điều hành và trình duyệt [1]. Dù tệp đến từ trình khách thư điện tử hay tải xuống từ cửa sổ trình duyệt mạng xã hội, dấu hiệu nguồn ngoài vẫn là căn cứ kỹ thuật để Microsoft Office áp dụng chính sách chặn thực thi mặc định [1]. Sự đối chiếu này giúp nhóm kiểm thử thiết kế bộ tiêu chí đánh giá thống nhất tại máy trạm cho các ca thực nghiệm dự kiến trên máy ảo cô lập.

## Ma trận liên kết vòng đời mối đe dọa với dấu hiệu nhận biết và điểm chặn phòng vệ

Để xây dựng tư duy phòng vệ có hệ thống, các giai đoạn từ khi tệp xuất hiện, tiếp cận môi trường đích cho đến khi gây tác hại lên tính bí mật, toàn vẹn và sẵn sàng cần được ánh xạ trực tiếp với dấu hiệu quan sát và chốt chặn kỹ thuật [1], [6], [12]. Nhìn lại lịch sử, sự kiện WM/Concept năm 1995 đã chứng minh tài liệu văn phòng không còn là dữ liệu thụ động mà có thể mang theo logic tự sao chép ngoài ý muốn, dẫn đến gián đoạn vận hành và tốn kém chi phí xử lý tại nhiều tổ chức. Từ bài học bối cảnh đó, ma trận phòng vệ hiện đại tập trung cắt đứt chuỗi sự kiện trước khi mã tự động có cơ hội vận hành [1], [12].

| Giai đoạn rủi ro | Dấu hiệu nhận biết kỹ thuật và nghiệp vụ | Điểm chặn phòng vệ tương ứng |
| :--- | :--- | :--- |
| Tiếp cận qua kênh truyền | Tệp định dạng `.docm`/`.xlsm` gửi trái quy trình hoặc từ nguồn chưa xác thực [1], [4], [5] | Bộ lọc cổng thư, xác minh kênh thứ hai, đào tạo nhận thức người dùng [4], [5] |
| Hiện diện trên thiết bị | Tệp lưu trên ổ đĩa mang nhãn nguồn Internet (Mark of the Web) [1] | Quét tệp thời gian thực của Microsoft Defender ngay khi ghi xuống đĩa [6] |
| Yêu cầu kích hoạt mã | Office hiển thị cảnh báo chặn macro hoặc chế độ Protected View [1] | Chính sách Trust Center khóa macro từ Internet, yêu cầu chữ ký số được duyệt [1] |
| Nguy cơ tác động CIA | Thay đổi bất thường trên dữ liệu, cấu hình hoặc hiệu năng ứng dụng [12] | Phân quyền tối thiểu, mã hóa dữ liệu, bản vá hệ thống và quy trình ứng phó [7], [9], [12] |

Một nguyên tắc phương pháp luận bắt buộc trong kiểm thử an toàn thông tin là phân biệt rạch ròi giữa dấu hiệu hiện diện, cảnh báo ngăn chặn và sự thực thi thực tế [1], [12]. Việc nhìn thấy tệp `.xlsm` trong thư mục tải xuống hoặc thấy thông báo màu đỏ chặn macro từ Internet của Office chỉ chứng minh điểm chặn chính sách đã phát huy tác dụng, hoàn toàn không được suy diễn rằng mã VBA đã chạy [1]. Ngược lại, kết luận về thực thi chỉ hợp lệ khi có bằng chứng đầu ra xác định trong phạm vi kiểm soát.

Cụ thể trong kế hoạch máy ảo cô lập của đề tài, nhóm thiết kế cặp đối chứng gồm T0 là tệp `.xlsx` không thể chứa macro, T1 là mẫu macro lành tính dự kiến bị chính sách chặn, và T2 là mẫu lành tính có chữ ký số được gọi thủ công [1]. Ngay cả ở ca T2 khi điều kiện nhà phát hành được phê duyệt thỏa mãn, kết quả dự kiến cũng chỉ giới hạn ở việc ghi chuỗi đối chứng `MACRO_DEMO_OK` vào đúng ô `KIEMTHU!B2` để xác nhận luồng chính sách. Mọi kết quả thử nghiệm tương tác trên máy ảo cô lập được đối chiếu trực tiếp với mã ca, ảnh chụp màn hình và nhật ký Process Monitor trong Chương 2 và biên bản thực nghiệm.

Cách tổ chức theo ma trận giúp người làm kiểm thử định vị chính xác lỗ hổng nằm ở khâu nhận thức con người, cấu hình ứng dụng hay lớp bảo vệ hệ điều hành [1], [6], [12]. Khi một chốt chặn đầu bị vượt qua do thao tác tải tệp, các lớp kiểm soát kế tiếp tại ứng dụng Office và trình chống mã độc vẫn duy trì khả năng cô lập rủi ro, bảo toàn trạng thái an toàn cho tài sản thông tin [1], [6].

## Kiểm soát thực thi VBA và quản lý tin cậy bằng chữ ký số trong Microsoft Office

Trọng tâm của phòng vệ đối với rủi ro macro nằm ở hệ thống quản lý chính sách thực thi bên trong Microsoft Office, đặc biệt là khu vực cấu hình Trust Center và cơ chế xử lý nhãn Mark of the Web (MotW) [1]. Khi một tệp tài liệu được tải về từ vùng không tin cậy như Internet, hệ điều hành gắn thuộc tính định danh nguồn gốc để Office tự động khóa quyền chạy mã VBA mà không cho phép kích hoạt tùy tiện bằng một cú nhấp chuột [1]. Cơ chế này chuyển trạng thái mặc định từ tin cậy mở sang từ chối mặc định đối với nội dung động ngoại lai.

Bên cạnh việc chặn theo nguồn gốc mạng, Trust Center cung cấp nhiều cấp độ kiểm soát macro nhằm cân bằng giữa nhu cầu tự động hóa nghiệp vụ hợp pháp và yêu cầu an ninh [1]. Trong môi trường quản trị chặt chẽ, cấu hình chỉ cho phép chạy các macro đã được ký số hợp lệ giúp loại bỏ toàn bộ mã VBA tự phát hoặc không rõ tác giả [1]. Ngược lại, việc tắt hoàn toàn mọi macro không thông báo phù hợp với những bộ phận chỉ xử lý văn bản và bảng tính thuần dữ liệu như định dạng `.xlsx` hoặc `.docx` [1].

Tuy nhiên, bản thân sự tồn tại của một chữ ký số đính kèm dự án VBA chưa đủ để mã được phép vận hành tự động trong mô hình bảo mật doanh nghiệp [1]. Hệ thống yêu cầu chứng thư số đó phải toàn vẹn, còn hiệu lực và quan trọng nhất là thuộc danh sách nhà phát hành được phê duyệt (Trusted Publishers) trên máy trạm hoặc qua chính sách nhóm [1]. Nếu chứng thư chưa được đưa vào kho nhà phát hành tin cậy, ứng dụng vẫn giữ trạng thái chặn nhằm ngăn ngừa rủi ro từ chứng thư tự ký chưa qua thẩm định.

Ràng buộc kỹ thuật này giải thích trực tiếp thiết kế các ca kiểm thử T0, T1 và T2 trong giai đoạn thực nghiệm máy ảo sắp tới của báo cáo. Ở đó, T0 đóng vai trò mốc chuẩn không mã thực thi, T1 kiểm chứng kỳ vọng hệ thống từ chối mẫu macro lành tính chưa được cấp quyền, còn T2 phụ thuộc chặt chẽ vào điều kiện nhà phát hành đã được phê duyệt trước trong chính sách máy ảo [1]. Khi T2 được kích hoạt thủ công hợp lệ, kết quả dự kiến duy nhất là xuất hiện giá trị `MACRO_DEMO_OK` tại ô `KIEMTHU!B2`, không phát sinh bất kỳ tác vụ hệ thống nào khác.

Việc phân tách rõ điều kiện tiên quyết của T2 giúp quá trình đánh giá tuân thủ chặt chẽ chuẩn mực học thuật và phòng vệ, tránh nhầm lẫn giữa khả năng chặn mặc định với lỗi cấu hình thử nghiệm [1]. Mọi thông số thiết kế và tiêu chí nghiệm thu dự kiến được dùng làm mốc đối chiếu trực tiếp với kết quả quan sát thực tế tại biên bản thực nghiệm (lưu ý ca T2 chỉ chạy khi có chữ ký VBA được phê duyệt).

## Phòng vệ đa lớp với phần mềm chống mã độc và quản trị bản vá hệ thống

Kiểm soát chính sách bên trong ứng dụng văn phòng tuy thiết yếu nhưng cần được đặt trong kiến trúc phòng vệ chiều sâu kết hợp cùng phần mềm chống mã độc và quản lý bản vá định kỳ [6], [7], [8]. Microsoft Defender cung cấp lớp giám sát thời gian thực ngay tại cấp độ hệ thống tệp và bộ nhớ, cho phép rà soát các tệp Office ngay khi chúng được lưu từ trình duyệt hoặc trình khách thư điện tử xuống đĩa cứng [6]. Sự phối hợp giữa ứng dụng Office và dịch vụ bảo vệ đầu cuối giúp phát hiện sớm các mẫu hành vi hoặc cấu trúc bất thường ngay cả trong trường hợp người dùng thao tác sai quy trình [1], [6].

Trạng thái bảo vệ thời gian thực và độ mới của cơ sở dữ liệu nhận diện là hai yếu tố cần kiểm tra khi đánh giá antivirus [6]. Nếu dịch vụ giám sát bị vô hiệu hóa hoặc tệp định nghĩa quá hạn lâu ngày, khả năng nhận diện các biến thể rủi ro mới sẽ suy giảm đáng kể [6]. Trong môi trường máy ảo cô lập không kết nối mạng công cộng khi chạy thử nghiệm, việc kiểm tra trạng thái dịch vụ và phiên bản cơ sở dữ liệu hiện có là bước chuẩn bị bắt buộc để hiểu đúng ngữ cảnh phòng vệ của hệ thống.

Song song với phần mềm chống mã độc, quản trị bản vá thông qua Windows Update giữ vai trò khắc phục các lỗ hổng bảo mật ở tầng hệ điều hành, thư viện dùng chung và thành phần xử lý tệp [7]. Nhiều sự cố an toàn thông tin nghiêm trọng trong thực tế không chỉ dựa vào thao tác bật macro của người dùng mà còn khai thác lỗi phân tích cú pháp tài liệu trên phần mềm chưa cập nhật [7], [8]. Việc duy trì lịch trình cài đặt bản cập nhật bảo mật giúp thu hẹp bề mặt tấn công kỹ thuật một cách bền vững [7].

Tương tự, cơ chế Office updates đảm bảo bản thân bộ ứng dụng văn phòng nhận được các bản sửa lỗi an ninh cũng như những cải tiến mới nhất về chính sách chặn macro mặc định từ nhà sản xuất [1], [8]. Một hệ điều hành đã vá lỗi nhưng chạy phiên bản ứng dụng văn phòng cũ kỹ vẫn để lộ khoảng trống trong việc xử lý nhãn nguồn gốc tệp hoặc xác thực chữ ký số [1], [8]. Do đó, đồng bộ hóa chu kỳ cập nhật giữa hệ điều hành và phần mềm ứng dụng là yêu cầu cốt lõi của quản trị cấu hình an toàn [7], [8].

Trong kế hoạch thực hành của đề tài, ca kiểm thử U1 trên máy ảo cô lập được thiết kế chuyên biệt để xác minh trạng thái bật của Microsoft Defender, ngày cập nhật định nghĩa cùng lịch sử bản vá Windows và Office [6], [7], [8]. Kết quả dự kiến của U1 là thu thập được bức tranh cấu hình nền tảng minh bạch làm cơ sở giải thích cho các ca kiểm thử tài liệu, và các ô quan sát của U1 sẽ chỉ được điền khi có bằng chứng từ VM.

## Bảo vệ dữ liệu bằng mã hóa và khung quy trình ứng phó sự cố an toàn thông tin

Khi xây dựng chiến lược bảo vệ tài sản thông tin theo tam giác CIA, bên cạnh các biện pháp ngăn ngừa thực thi mã trái phép, tổ chức cần triển khai mã hóa dữ liệu nhằm bảo toàn tính bí mật ngay cả khi tệp hoặc thiết bị lưu trữ rơi vào tay đối tượng không có thẩm quyền [9], [10], [11]. Ở cấp độ tệp tin đơn lẻ, tính năng mã hóa bằng mật khẩu của Microsoft Word sử dụng thuật toán mật mã hiện đại để khóa nội dung tài liệu, chỉ cho phép giải mã khi cung cấp đúng khóa xác thực [9]. Biện pháp này phù hợp để bảo vệ các báo cáo nhạy cảm trước khi lưu trữ hoặc chia sẻ có kiểm soát.

Ở phạm vi rộng hơn, mã hóa toàn bộ ổ đĩa bằng BitLocker bảo vệ dữ liệu ở trạng thái nghỉ trước nguy cơ thất lạc, mất cắp thiết bị vật lý hoặc truy cập trái phép ngoại tuyến vào phân vùng hệ thống [10]. Trong khi đó, giao thức TLS theo khuyến nghị của NIST đảm nhận việc mã hóa dữ liệu trên đường truyền mạng, chống lại nguy cơ đánh cắp thông tin khi trao đổi tệp qua dịch vụ thư điện tử và đám mây [11]. Ba lớp mã hóa cấp tệp, cấp ổ đĩa và cấp đường truyền bổ trợ lẫn nhau nhưng mỗi lớp giải quyết một mối đe dọa riêng biệt [9], [10], [11].

Để kiểm chứng cơ chế bảo vệ tính bí mật ở mức ứng dụng, đề tài thiết kế ca mô phỏng K1 thử nghiệm tính năng đặt mật khẩu mã hóa tài liệu Word hoàn toàn trên tập dữ liệu giả lập [9]. Kết quả dự kiến là khi nhập đúng mật khẩu đã thiết lập, nội dung văn bản giả lập hiển thị nguyên vẹn; ngược lại, khi nhập sai mật khẩu, ứng dụng từ chối mở tệp và không làm lộ dữ liệu bên trong [9]. Mọi kết luận đối với ca K1 được đối chiếu trực tiếp với hai lượt thử nghiệm mật khẩu sai và đúng trên giao diện Microsoft Word trong biên bản thực nghiệm.

Mảnh ghép hoàn chỉnh cuối cùng của hệ thống phòng vệ là quy trình ứng phó sự cố an toàn thông tin theo hướng dẫn NIST SP 800-61r3, tích hợp quản trị rủi ro xuyên suốt từ khâu chuẩn bị, phát hiện và phân tích, đến ngăn chặn, khắc phục và phục hồi [12]. Giai đoạn chuẩn bị thiết lập sẵn chính sách Trust Center, bản sao lưu ngoại tuyến, cấu hình Defender và kênh báo cáo nội bộ rõ ràng [1], [6], [12]. Khi người dùng phát hiện tệp nghi vấn từ email hoặc mạng xã hội, bước phân tích phải xác định chính xác sự kiện mới dừng ở mức nhận tệp, bị cảnh báo chặn hay đã phát sinh thực thi [1], [12].

Nếu xác định có sự cố thực sự xảy ra, hoạt động ngăn chặn ưu tiên cô lập máy trạm khỏi mạng nội bộ để cắt đứt khả năng liên lạc hoặc lan rộng, sau đó tiến hành loại bỏ tác nhân gây hại, khôi phục hệ thống từ bản sao lưu sạch và rà soát bản vá [7], [8], [12]. Kết thúc chu trình, việc đúc rút bài học kinh nghiệm giúp tổ chức cập nhật lại bộ quy tắc lọc, tinh chỉnh chính sách kiểm soát macro và nâng cao chất lượng đào tạo nhận thức cho chu kỳ vận hành tiếp theo [1], [12].

## Tài liệu tham khảo

[1] Microsoft Learn. [Macros from the internet are blocked by default in Office](https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked).

[2] Microsoft. [Security Intelligence Report, volume 7, tháng 1 đến tháng 6 năm 2009](https://download.microsoft.com/download/A/3/0/A30A60D9-1303-4B6A-91B7-BB24E0211B05/Microsoft_Security_Intelligence_Report_volume_7_Jan-Jun2009.pdf#page=19).

[3] Federal Bureau of Investigation. [Melissa Virus](https://www.fbi.gov/history/cases-and-criminals/melissa-virus).

[4] Federal Trade Commission. [How To Recognize and Avoid Phishing Scams](https://consumer.ftc.gov/articles/how-recognize-avoid-phishing-scams).

[5] Federal Trade Commission. [How are scammers trying to reach you?](https://consumer.ftc.gov/consumer-alerts/2026/05/how-are-scammers-trying-reach-you).

[6] Microsoft Learn. [Microsoft Defender Antivirus in Windows](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-windows).

[7] Microsoft Support. [Windows Update FAQ](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/windows-update-faq).

[8] Microsoft Support. [How to update Microsoft 365 or Office for Windows](https://support.microsoft.com/en-us/office/lifecycle/officeinstall/how-to-update-microsoft-365-or-office-for-windows).

[9] Microsoft Support. [Protect a Word document with a password](https://support.microsoft.com/en-us/word/protect-a-word-document-with-a-password).

[10] Microsoft Learn. [BitLocker device encryption](https://learn.microsoft.com/windows/security/information-protection/bitlocker/bitlocker-overview).

[11] NIST. [Guidelines for the Selection, Configuration, and Use of TLS Implementations, SP 800-52 Rev. 2](https://doi.org/10.6028/NIST.SP.800-52r2).

[12] NIST. [Incident Response Recommendations and Considerations for Cybersecurity Risk Management, SP 800-61 Rev. 3](https://doi.org/10.6028/NIST.SP.800-61r3).

[13] Microsoft Support. [Change macro security settings in Excel](https://support.microsoft.com/en-us/excel/change-macro-security-settings-in-excel).
