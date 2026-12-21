# Kế hoạch dự án Mã độc Macro

| Thành viên | Mã sinh viên |
| --- | --- |
| Đinh Gia Bảo | dtc245220019 |
| Trần Đặng Công Tâm | dtc245220005 |

**Mục tiêu.** Giải thích lịch sử, đặc điểm, tác hại và cơ chế mã độc qua macro Office. Đối chiếu hai kênh phát tán là email và mạng xã hội, demo điểm chặn bằng mẫu lành tính trên máy ảo cô lập, kiểm chứng antivirus, cập nhật bảo mật và mã hóa dữ liệu. Tổng hợp thành báo cáo Word để in.

**Điểm bắt đầu.** Trong lần kiểm tra ngày 07/12/2026, Antigravity đã đọc ba tệp bàn giao và trả lời hướng dẫn trong chat. Workspace có gói bàn giao. Các thư mục `bao-cao/`, `lab/`, tệp mẫu, minh chứng và bản Word vẫn chờ triển khai.

**Tiến độ đề xuất.** 15 ngày làm việc tính từ ngày nhóm bắt đầu. Nhóm điền ba hạn nộp khi nhận lịch của giảng viên. Hoàn thành lý thuyết trước khi thực nghiệm, sau đó dùng kết quả để xây dựng quy trình ứng phó và báo cáo tổng kết. Ngày cuối mỗi mốc dành cho kiểm tra chéo và chạy thử phần trình bày.

| Mốc | Thời lượng | Đinh Gia Bảo | Trần Đặng Công Tâm | Sản phẩm nộp |
| --- | --- | --- | --- | --- |
| Lần 1 · Kiểm tra kỹ năng 1 | Ngày 1–5 | Viết khái niệm, đặc điểm, phân loại, lịch sử và tác hại | Phân tích VBA, đối chiếu email với mạng xã hội và lập ma trận phòng chống | Báo cáo lý thuyết có dòng thời gian, sơ đồ và trích dẫn |
| Lần 2 · Kiểm tra kỹ năng 2 | Ngày 6–10 | Chuẩn bị VM, xác minh antivirus và bản vá, chạy các ca và trình diễn | Soạn mô phỏng email/mạng xã hội, kiểm tra cách ly, thử mã hóa Word và ghi bằng chứng | Kịch bản, biên bản, ảnh hoặc nhật ký, video hoặc demo trực tiếp |
| Lần 3 · Kiểm tra kỹ năng 3 | Ngày 11–15 | Viết quy trình ứng phó và diễn tập khôi phục VM | Ghép minh chứng, biên tập Word, rà định dạng và chuẩn bị bản in | Quy trình ứng phó, báo cáo Word tối thiểu 30 trang nội dung chính, PDF đối chiếu và bản in |

## Lần 1 · Tổng quan và phân tích cơ chế

1. **Ngày 1–2.** Bảo viết khái niệm, đặc điểm và cách phân loại mã độc theo hành vi. Dùng bảng virus, worm, trojan, ransomware và spyware để giải thích tác động lên tính bí mật, toàn vẹn và sẵn sàng. Lập dòng thời gian từ WM/Concept năm 1995 và Melissa năm 1999 đến thay đổi trong cách Office kiểm soát macro từ Internet. Tâm xác định phạm vi VBA và kiểm tra sớm Excel desktop, Word desktop trên VM. [Microsoft Security Intelligence Report](https://download.microsoft.com/download/A/3/0/A30A60D9-1303-4B6A-91B7-BB24E0211B05/Microsoft_Security_Intelligence_Report_volume_7_Jan-Jun2009.pdf#page=19) · [Hồ sơ Melissa của FBI](https://www.fbi.gov/history/cases-and-criminals/melissa-virus) · [Microsoft Learn về chặn macro từ Internet](https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked)
2. **Ngày 3–4.** Tâm phân biệt macro tự động hóa hợp lệ, macro bị lạm dụng và virus macro có khả năng lây lan. Vẽ hai nhánh phát tán, email và mạng xã hội, cùng hội tụ tại bước tiếp nhận tài liệu. Tiếp tục sơ đồ qua quyết định của Office, khả năng thực thi, tác hại và dấu vết. Dùng một nhánh minh họa riêng trên sơ đồ để giải thích trường hợp mã độc tiếp tục lan sang người nhận khác, dựa trên lịch sử và ở mức khái niệm. Ghi điều kiện phiên bản, nguồn tệp, chữ ký và chính sách đối với `.xlsm` hoặc `.docm`. [Microsoft Learn về kiểm soát VBA](https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked) · [FTC về dấu hiệu trên email](https://consumer.ftc.gov/articles/how-recognize-avoid-phishing-scams) · [FTC về tin nhắn mạng xã hội](https://consumer.ftc.gov/consumer-alerts/2026/05/how-are-scammers-trying-reach-you)
3. **Ngày 5.** Hai thành viên rà thuật ngữ, nguồn và sơ đồ. Dùng bảng dưới đây để liên kết từng bước với dấu hiệu và biện pháp tương ứng. Báo cáo lần 1 hoàn tất khi người đọc hiểu hai kênh khác nhau ở bước tiếp nhận và cùng chịu kiểm soát macro khi tài liệu được mở.

| Giai đoạn | Dấu hiệu cần giải thích | Kiểm soát hoặc ứng phó |
| --- | --- | --- |
| Email đến người nhận | Tệp đính kèm ngoài dự kiến | Lọc thư, xác minh người gửi qua kênh đã biết, báo thư đáng ngờ |
| Bài đăng hoặc tin nhắn mạng xã hội đến người nhận | Đường dẫn hoặc tệp chia sẻ ngoài dự kiến | Xác minh nguồn độc lập, dùng chức năng báo cáo trên nền tảng |
| Tài liệu được mở trong Office | Cảnh báo bảo mật, trạng thái chính sách macro | Chặn macro nguồn Internet, quản lý chữ ký và nhà phát hành, cập nhật Office |
| Nghi ngờ tệp đã chạy | Dấu vết theo thời điểm, cảnh báo thiết bị nếu có, dấu hiệu thay đổi dữ liệu | Antivirus, xác minh phạm vi, cô lập và thu thập bằng chứng |
| Bảo vệ và khôi phục dữ liệu | Tài liệu nhạy cảm cần kiểm soát đọc hoặc dữ liệu cần phục hồi | Mã hóa tệp và quản lý mật khẩu, phân quyền, sao lưu và thử khôi phục |

## Lần 2 · Thực nghiệm trên máy ảo cô lập

**Mô hình.** Máy thật chạy hypervisor → một VM Windows 11 → Excel và Word desktop. Cập nhật VM sạch tại bước chuẩn bị, lưu ảnh xác minh rồi tạo snapshot. Trước khi mở mẫu, ngắt mạng của VM, tắt thư mục chia sẻ, clipboard và kéo thả hai chiều. VM dùng tài khoản thử nghiệm và dữ liệu giả. Chuẩn bị snapshot có chính sách chặn và, nếu có, snapshot với cấu hình chữ ký được phê duyệt. Ghi bản dựng Windows, Office, tên snapshot, trạng thái mạng và chính sách macro vào biên bản.

**Hai kênh phát tán trong demo.** Dùng hai màn hình hoặc slide ngoại tuyến, ghi rõ **mô phỏng**. Màn hình email biểu diễn người nhận thấy biểu tượng tệp đính kèm. Màn hình mạng xã hội biểu diễn người nhận thấy một mục chia sẻ tài liệu bằng đường dẫn dạng chữ. Cả hai dẫn bằng sơ đồ đến cùng một bảng tính cục bộ. Thêm khung sơ đồ thể hiện nguy cơ lan tiếp nếu tài liệu bị chia sẻ lại. Người trình bày chuyển các khung thủ công, dùng tình huống giả và gắn dấu hiệu, hành động xác minh cùng điểm chặn vào từng bước.

**Mẫu và công cụ.** Chuẩn bị `macro-control.xlsx` và `macro-demo.xlsm` với cùng trang tính `KIEMTHU` và ô `B2` ban đầu để trống. Macro được gọi thủ công, chỉ ghi chuỗi `MACRO_DEMO_OK` vào ô `KIEMTHU!B2`. Dùng Excel và công cụ chụp/quay màn hình để lấy bằng chứng chính. Dùng PowerShell `Get-FileHash` để lấy SHA-256 của bản mẫu trước khi mở. Nếu có Process Monitor, lọc theo tiến trình Excel, đường dẫn mẫu và khung thời gian của lượt thử để ghi nhận truy cập tệp bổ trợ. [Microsoft Sysinternals Process Monitor](https://learn.microsoft.com/en-us/sysinternals/downloads/procmon)

| Ca | Đầu vào và điều kiện | Quan sát dự kiến |
| --- | --- | --- |
| E1 · Email mô phỏng | Màn hình offline chứa biểu tượng tệp đính kèm và dữ liệu giả | Người xem chỉ ra điểm tiếp nhận, dấu hiệu và hành động báo cáo. Sơ đồ dẫn sang T1 |
| S1 · Mạng xã hội mô phỏng | Màn hình offline chứa mục chia sẻ tài liệu và đường dẫn dạng chữ | Người xem chỉ ra điểm tiếp nhận, cách xác minh nguồn và nguy cơ chia sẻ lại. Sơ đồ dẫn sang T1 |
| T0 · Đối chứng | Mở `macro-control.xlsx` trên snapshot dùng cho T1 | B2 trống, bảng tính đối chứng không cung cấp macro mẫu |
| T1 · Bị chặn | Mở `macro-demo.xlsm` trên snapshot chặn VBA với thông báo. Giữ nguyên trạng thái chặn | Macro mẫu không chạy, B2 trống. Ghi nội dung cảnh báo thực tế nếu xuất hiện |
| T2 · Được phép theo chính sách | Mở cùng bản `macro-demo.xlsm` đã ký trên cấu hình VM cho phép macro ký bởi nhà phát hành đã được tin cậy. Xác nhận B2 trống sau khi mở, sau đó gọi macro thủ công | B2 chuyển thành `MACRO_DEMO_OK` sau thao tác gọi. Ảnh trước và sau cùng cấu hình chứng minh điều kiện thử |
| U1 · Antivirus và bản vá | VM sạch ở bước chuẩn bị | Ghi antivirus đang hoạt động, trạng thái bảo vệ thời gian thực, thời điểm cập nhật cơ sở nhận diện, lịch sử bản vá Windows và bản dựng Office |
| K1 · Mã hóa tệp | Một tệp Word riêng chứa dữ liệu giả và được mã hóa bằng mật khẩu | Mở lại tệp, mật khẩu sai bị từ chối và mật khẩu đúng mở được. Ảnh minh chứng chỉ hiện kết quả |

Ưu tiên dùng cùng bản `.xlsm` đã ký cho T1 và T2 để chỉ thay điều kiện chính sách. Nếu môi trường thiếu cấu hình chữ ký được phê duyệt, tiếp tục T0 và T1 với mẫu cục bộ, ghi T2 là **chưa thực nghiệm** và nêu điều kiện còn thiếu. Giữ các cơ chế bảo vệ của Office trong suốt demo. [Microsoft Support về thiết lập bảo mật macro trong Excel](https://support.microsoft.com/en-us/excel/change-macro-security-settings-in-excel)

1. **Ngày 6–7.** Bảo làm U1 trên VM sạch. Ưu tiên Microsoft Defender Antivirus tích hợp, kiểm tra bảo vệ thời gian thực và cập nhật cơ sở nhận diện. Nếu tiêu chí môn học yêu cầu minh chứng cài mới antivirus, dùng sản phẩm đã được giảng viên chấp thuận và ghi rõ tên, bản dựng cùng trạng thái sau cài. Kiểm tra và cài các cập nhật bảo mật mới nhất được cung cấp cho bản Windows và kênh Office của VM tại ngày chạy. Lưu lịch sử Windows Update, mã KB áp dụng nếu hiển thị, bản dựng Office và thời điểm kiểm tra sau khi khởi động lại nếu cần. Tâm dựng màn hình E1/S1 và xác nhận lại trạng thái cô lập trước thử mẫu. [Microsoft Defender Antivirus](https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-windows) · [Windows Update](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/windows-update-faq) · [Cập nhật Office trên Windows](https://support.microsoft.com/en-us/office/lifecycle/officeinstall/how-to-update-microsoft-365-or-office-for-windows)
2. **Ngày 8–9.** Bảo chạy T0–T2 theo điều kiện thiết lập, khôi phục snapshot thích hợp trước mỗi lượt và dùng bản mẫu ban đầu. Tâm ghi giờ UTC+7, SHA-256, cấu hình, B2 trước/sau và đường dẫn minh chứng. Nếu kết quả khác dự kiến, lưu lượt đó và ghi nguyên nhân đã xác minh hoặc đang kiểm tra. Dùng dấu vết truy cập tệp để xác nhận thao tác với tệp và dùng B2 cùng trình tự thao tác để nhận biết kết quả macro mẫu.
3. **Ngày 8–9, song song.** Tâm chạy K1 trên Word desktop với tài liệu riêng chứa dữ liệu giả. Vào **File → Info → Protect Document → Encrypt with Password**, đặt mật khẩu thử và lưu. Đóng rồi mở lại với mật khẩu sai và đúng, ghi kết quả ở hai lượt và giữ riêng mật khẩu. Trong báo cáo, giải thích mã hóa tệp và BitLocker bảo vệ dữ liệu lưu trữ ở các phạm vi khác nhau, HTTPS/TLS bảo vệ dữ liệu trên đường truyền và SHA-256 dùng để đối chiếu tính toàn vẹn. Kiểm soát quyền chạy macro vẫn thuộc chính sách Office. [Mã hóa tài liệu Word bằng mật khẩu](https://support.microsoft.com/en-us/word/protect-a-word-document-with-a-password) · [Microsoft Learn về BitLocker](https://learn.microsoft.com/windows/security/information-protection/bitlocker/bitlocker-overview) · [NIST về TLS](https://doi.org/10.6028/NIST.SP.800-52r2)
4. **Ngày 10.** Quay video hoặc tập demo trực tiếp khoảng 6–8 phút. Mở bằng U1 và sơ đồ VM, sau đó trình bày E1 và S1, T0/T1 và T2 nếu đủ điều kiện. Kết thúc bằng K1 và bảng liên kết dấu hiệu với biện pháp phòng vệ. Hoàn tất khi E1/S1 có hình minh họa được gắn nhãn, T0/T1/U1/K1 có minh chứng thật, T2 có trạng thái thực và các mã ca khớp giữa nội dung trình bày với biên bản.

**Mẫu biên bản từng lượt**  
`Mã ca/lượt | Giờ UTC+7 | Snapshot và bản dựng Excel | Tệp và SHA-256 | Chính sách | B2 trước/sau | Dự kiến | Quan sát thực tế | Ảnh/nhật ký | Kết luận`  
Dùng đường dẫn tương đối đến bằng chứng. Để trống kết quả khi chuẩn bị biểu mẫu. Sau khi kiểm thử, đánh dấu **đạt**, **khác dự kiến** hoặc **chưa thực nghiệm**.

## Lần 3 · Ứng phó, phòng chống và tổng kết

1. **Ngày 11–12.** Bảo diễn tập tình huống người dùng báo một tệp Excel đáng ngờ. Nếu thấy cảnh báo chặn và chưa thấy dấu hiệu thực thi thì ghi nhận và xác minh phạm vi. Nếu nghi đã thực thi thì cô lập máy, báo người phụ trách, bảo toàn tài liệu và nhật ký, xác định phạm vi, cách ly mẫu theo quy trình, khôi phục từ trạng thái đã xác minh và kiểm tra lại chính sách. Trong VM, lưu bằng chứng trước khi khôi phục snapshot và xác nhận máy trở về trạng thái ban đầu. Ghi người chịu trách nhiệm, thời điểm, quyết định và tiêu chí đóng sự cố. [NIST SP 800-61 Rev. 3](https://doi.org/10.6028/NIST.SP.800-61r3)
2. **Ngày 13–14.** Tâm lập ma trận biện pháp gồm phòng tránh (chặn macro từ Internet, chỉ cho phép macro đã phê duyệt, hướng dẫn báo tài liệu đáng ngờ), phát hiện (cảnh báo Office, nhật ký thiết bị đầu cuối nếu có, đối chiếu thời điểm và hành vi) và khắc phục (cách ly, khôi phục, xác minh cấu hình). Mỗi dòng ghi mục tiêu, người phụ trách và bằng chứng xác minh hoặc trạng thái đề xuất. Sau bìa và mục lục, trình bày mục tiêu, phạm vi, lý thuyết, kịch bản, kết quả, ứng phó và giải pháp. Kết thúc bằng kết luận, tài liệu tham khảo và phụ lục. [Microsoft Learn về chính sách macro Office](https://learn.microsoft.com/en-us/microsoft-365-apps/security/internet-macros-blocked)
3. **Ngày 15.** Hai thành viên kiểm tra họ tên và mã sinh viên, quy chuẩn trình bày, số hình/bảng, trích dẫn và sự thống nhất giữa video với biên bản. Hoàn tất khi có biên bản diễn tập ứng phó, bản Word đạt tiêu chí dưới đây và bản in đã được kiểm tra.

## Báo cáo Word và bản in

| Phần nội dung chính | Số trang dự kiến |
| --- | ---: |
| Mở đầu, mục tiêu, phạm vi và phương pháp | 3 |
| Khái niệm, đặc điểm, phân loại, lịch sử và tác hại | 6 |
| Cơ chế và hai kênh phát tán, điểm phòng chống qua từng bước | 6 |
| Antivirus, bản vá, chính sách macro và mã hóa dữ liệu | 5 |
| Mô hình VM, kịch bản demo, bằng chứng và phân tích kết quả | 7 |
| Ứng phó, khôi phục và ma trận biện pháp | 4 |
| Kết luận, giới hạn thực nghiệm và hướng hoàn thiện | 2 |
| **Tổng nội dung chính dự kiến** | **33** |

- Lưu bản chỉnh sửa tại `bao-cao/bao-cao-tong-ket.docx` và bản duyệt in tại `bao-cao/bao-cao-tong-ket.pdf`. Mục tiêu có ít nhất **30 trang nội dung chính**. Bìa, mục lục, tài liệu tham khảo và phụ lục được tính riêng trong kế hoạch này.
- Theo mẫu giảng viên nếu có. Bản dự thảo dùng A4, kiểu tiêu đề Word để tạo mục lục tự động, đánh số trang, chú thích hình/bảng và trích dẫn nhất quán. Giải thích ý nghĩa sau mỗi hình hoặc bảng bằng chứng.
- Cập nhật mục lục, xuất PDF từ bản Word cuối và kiểm tra dải trang nội dung chính, lề, chữ tiếng Việt, ngắt trang, hình, bảng và số trang. Dùng bản PDF đã kiểm tra để in. Nhóm đối chiếu số trang và kiểm tra độ rõ của các ảnh minh chứng trên bản in.

## Phụ thuộc và phương án xử lý

| Điều kiện | Việc cần làm |
| --- | --- |
| Chưa có lịch hoặc mẫu báo cáo chính thức | Dùng lịch tương đối và cấu trúc đề xuất. Cập nhật khi giảng viên công bố |
| VM hoặc Excel desktop chưa sẵn sàng | Soạn báo cáo lần 1, kịch bản và biểu mẫu trước. Xếp lịch chạy trên VM được cấp trước mốc 2 |
| Macro bị chặn khác dự kiến | Lưu ảnh và ghi bản dựng, nguồn gốc tệp, cấu hình chính sách. So sánh với tài liệu Microsoft trước khi kết luận |
| Video hoặc demo trực tiếp gặp lỗi | Dùng ảnh và nhật ký thật đã lưu, kèm lượt chạy và thời điểm tương ứng |

Theo dõi bàn giao từng đầu việc tại [checklist dự án](todo.md).
