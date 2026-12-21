import os
import docx
from docx.shared import Cm, Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DOCX = os.path.join(ROOT, "bao-cao", "bao-cao-tong-ket.docx")

IMG_1_1 = os.path.join(ROOT, "bao-cao", "so-do", "hinh-1-1-co-che-macro-email.png")
IMG_1_2 = os.path.join(ROOT, "bao-cao", "so-do", "hinh-1-2-hai-kenh-hoi-tu.png")
IMG_2_1 = os.path.join(ROOT, "bao-cao", "so-do", "hinh-2-1-kien-truc-lab.png")
IMG_3_1 = os.path.join(ROOT, "bao-cao", "so-do", "hinh-3-1-quy-trinh-ung-pho-nist.png")
IMG_E1 = os.path.join(ROOT, "lab", "minh-chung-demo", "E1-demo.png")
IMG_S1 = os.path.join(ROOT, "lab", "minh-chung-demo", "S1-demo.png")
IMG_U1 = os.path.join(ROOT, "lab", "minh-chung", "EV_U1_01_DEFENDER_PATCH_STATUS.png")
IMG_ISO = os.path.join(ROOT, "lab", "minh-chung", "EV_ISO_02_VM_ISOLATED_POLICY.png")
IMG_T0 = os.path.join(ROOT, "lab", "minh-chung", "EV_T0_03_XLSX_CONTROL_EMPTY_B2.png")
IMG_T1 = os.path.join(ROOT, "lab", "minh-chung", "EV_T1_04_POLICY_BLOCKED_EMPTY_B2.png")
IMG_PM_T1 = os.path.join(ROOT, "lab", "minh-chung", "EV_PROCMON_T1_EXCEL_TRACE.png")
IMG_K1A = os.path.join(ROOT, "lab", "minh-chung", "EV_K1_06A_WRONG_PASSWORD_DENIED.png")
IMG_K1B = os.path.join(ROOT, "lab", "minh-chung", "EV_K1_06B_CORRECT_PASSWORD_DECRYPTED.png")
IMG_M3A = os.path.join(ROOT, "lab", "minh-chung", "EV_M3_07A_PRE_RECOVERY.png")
IMG_M3B = os.path.join(ROOT, "lab", "minh-chung", "EV_M3_07B_POST_RECOVERY_VERIFIED.png")

BLACK = RGBColor(0, 0, 0)

def set_run_font(run, name="Times New Roman", size=13, bold=False, italic=False, color=BLACK):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), name)

def setup_a4_margins(section):
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(3.5)
    section.right_margin = Cm(2.0)
    section.header_distance = Cm(1.2)
    section.footer_distance = Cm(1.2)

def add_page_number_footer(section, num_format="decimal", restart_at_1=True):
    footer = section.footer
    footer.is_linked_to_previous = False
    section.header.is_linked_to_previous = False
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.first_line_indent = Cm(0)
    run = p.add_run()
    set_run_font(run, size=13)
    fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = " PAGE "
    fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "separate")
    fld3 = OxmlElement("w:fldChar"); fld3.set(qn("w:fldCharType"), "end")
    run._r.append(fld1); run._r.append(instr); run._r.append(fld2); run._r.append(fld3)

    sectPr = section._sectPr
    pgNumType = sectPr.find(qn("w:pgNumType"))
    if pgNumType is None:
        pgNumType = OxmlElement("w:pgNumType")
        sectPr.append(pgNumType)
    pgNumType.set(qn("w:fmt"), num_format)
    if restart_at_1:
        pgNumType.set(qn("w:start"), "1")

def add_cover_borders(section):
    sectPr = section._sectPr
    pgBorders = OxmlElement("w:pgBorders")
    pgBorders.set(qn("w:offsetFrom"), "page")
    for side in ("top", "left", "bottom", "right"):
        b = OxmlElement(f"w:{side}")
        b.set(qn("w:val"), "double")
        b.set(qn("w:sz"), "6")
        b.set(qn("w:space"), "24")
        b.set(qn("w:color"), "000000")
        pgBorders.append(b)
    sectPr.append(pgBorders)

def add_toc_field(doc, instr_text, placeholder_text):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run()
    set_run_font(r, size=13)
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = f" {instr_text} "
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "separate")
    r._r.append(f1); r._r.append(it); r._r.append(f2)
    r_ph = p.add_run(placeholder_text)
    set_run_font(r_ph, size=12, italic=True)
    r_end = p.add_run()
    f3 = OxmlElement("w:fldChar"); f3.set(qn("w:fldCharType"), "end")
    r_end._r.append(f3)

def configure_styles(doc):
    # Normal
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(13)
    normal.font.color.rgb = BLACK
    pf = normal.paragraph_format
    pf.line_spacing = 1.3
    pf.space_before = Pt(6)
    pf.space_after = Pt(6)
    pf.first_line_indent = Cm(1.0)
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # Heading 1 (Chapter title)
    h1 = doc.styles["Heading 1"]
    h1.font.name = "Times New Roman"
    h1.font.size = Pt(14)
    h1.font.bold = True
    h1.font.color.rgb = BLACK
    h1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h1.paragraph_format.page_break_before = True
    h1.paragraph_format.space_before = Pt(0)
    h1.paragraph_format.space_after = Pt(12)
    h1.paragraph_format.first_line_indent = Cm(0)
    h1.paragraph_format.line_spacing = 1.3

    # Heading 2 (1.1., 2.1., 3.1.)
    h2 = doc.styles["Heading 2"]
    h2.font.name = "Times New Roman"
    h2.font.size = Pt(13)
    h2.font.bold = True
    h2.font.color.rgb = BLACK
    h2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h2.paragraph_format.space_before = Pt(12)
    h2.paragraph_format.space_after = Pt(6)
    h2.paragraph_format.keep_with_next = True
    h2.paragraph_format.first_line_indent = Cm(0)
    h2.paragraph_format.line_spacing = 1.3

    # Heading 3 (1.1.1., 2.1.1.)
    h3 = doc.styles["Heading 3"]
    h3.font.name = "Times New Roman"
    h3.font.size = Pt(13)
    h3.font.bold = True
    h3.font.italic = True
    h3.font.color.rgb = BLACK
    h3.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h3.paragraph_format.space_before = Pt(8)
    h3.paragraph_format.space_after = Pt(4)
    h3.paragraph_format.keep_with_next = True
    h3.paragraph_format.first_line_indent = Cm(0)
    h3.paragraph_format.line_spacing = 1.3

    # Caption (Figures)
    cap = doc.styles["Caption"]
    cap.font.name = "Times New Roman"
    cap.font.size = Pt(13)
    cap.font.bold = False
    cap.font.italic = True
    cap.font.color.rgb = BLACK
    cap.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(4)
    cap.paragraph_format.space_after = Pt(6)
    cap.paragraph_format.first_line_indent = Cm(0)

    # Caption Table (Tables, per ICTU Buoi 7 p. 162)
    from docx.enum.style import WD_STYLE_TYPE
    if "Caption Table" not in [s.name for s in doc.styles]:
        ct = doc.styles.add_style("Caption Table", WD_STYLE_TYPE.PARAGRAPH)
    else:
        ct = doc.styles["Caption Table"]
    ct.base_style = cap
    ct.font.name = "Times New Roman"
    ct.font.size = Pt(13)
    ct.font.bold = False
    ct.font.italic = True
    ct.font.color.rgb = BLACK
    ct.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    ct.paragraph_format.space_before = Pt(6)
    ct.paragraph_format.space_after = Pt(4)
    ct.paragraph_format.keep_with_next = True
    ct.paragraph_format.first_line_indent = Cm(0)

    # Enable updateFields in settings.xml
    settings = doc.settings.element
    if settings.find(qn("w:updateFields")) is None:
        uf = OxmlElement("w:updateFields")
        uf.set(qn("w:val"), "true")
        settings.append(uf)

def add_chapter(doc, chap_num, chap_title):
    p = doc.add_paragraph(style="Heading 1")
    r1 = p.add_run(f"CHƯƠNG {chap_num}.")
    set_run_font(r1, size=14, bold=True)
    r1.add_break()
    r2 = p.add_run(chap_title.upper())
    set_run_font(r2, size=14, bold=True)
    return p

def add_unnumbered_h1(doc, title, page_break=True):
    p = doc.add_paragraph(style="Heading 1")
    p.paragraph_format.page_break_before = page_break
    r = p.add_run(title.upper())
    set_run_font(r, size=14, bold=True)
    return p

def add_h2(doc, text):
    p = doc.add_paragraph(style="Heading 2")
    r = p.add_run(text)
    set_run_font(r, size=13, bold=True)
    return p

def add_h3(doc, text):
    p = doc.add_paragraph(style="Heading 3")
    r = p.add_run(text)
    set_run_font(r, size=13, bold=True, italic=True)
    return p

def add_p(doc, text, bold_prefix=None, indent=True):
    p = doc.add_paragraph(style="Normal")
    if not indent:
        p.paragraph_format.first_line_indent = Cm(0)
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        set_run_font(rb, size=13, bold=True)
    r = p.add_run(text)
    set_run_font(r, size=13)
    return p

def add_bullet(doc, bold_prefix, text):
    p = doc.add_paragraph(style="Normal")
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.left_indent = Cm(0.8)
    r0 = p.add_run("• ")
    set_run_font(r0, size=13)
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        set_run_font(rb, size=13, bold=True)
    r = p.add_run(text)
    set_run_font(r, size=13)
    return p

def add_code(doc, code_text):
    p = doc.add_paragraph(style="Normal")
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.left_indent = Cm(0.6)
    p.paragraph_format.right_indent = Cm(0.6)
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(6)
    pPr = p._p.get_or_add_pPr()
    pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:top w:val="single" w:sz="4" w:space="4" w:color="000000"/><w:left w:val="single" w:sz="4" w:space="6" w:color="000000"/><w:bottom w:val="single" w:sz="4" w:space="4" w:color="000000"/><w:right w:val="single" w:sz="4" w:space="6" w:color="000000"/></w:pBdr>')
    pPr.append(pBdr)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F5F5F5"/>')
    pPr.append(shd)
    r = p.add_run(code_text)
    set_run_font(r, name="Consolas", size=11)
    return p

def add_figure(doc, img_path, caption_text, width_cm=14.8):
    p_img = doc.add_paragraph(style="Normal")
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.first_line_indent = Cm(0)
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(img_path, width=Cm(width_cm))

    p_cap = doc.add_paragraph(style="Caption")
    r = p_cap.add_run(caption_text)
    set_run_font(r, size=13, italic=True)

def add_table_with_caption(doc, caption_text, headers, rows, col_widths_cm=None, font_size=11.5):
    p_cap = doc.add_paragraph(style="Caption Table")
    r = p_cap.add_run(caption_text)
    set_run_font(r, size=13, italic=True)

    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.style = "Table Grid"
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False

    def style_row(row, cells_text, is_header=False):
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
        if is_header:
            trPr.append(OxmlElement("w:tblHeader"))
        for ci, txt in enumerate(cells_text):
            cell = row.cells[ci]
            if col_widths_cm and ci < len(col_widths_cm):
                cell.width = Cm(col_widths_cm[ci])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if is_header:
                tcPr = cell._tc.get_or_add_tcPr()
                tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="E6E6E6"/>'))
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if is_header else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            r = p.add_run(txt)
            set_run_font(r, size=font_size, bold=is_header)

    style_row(tbl.rows[0], headers, is_header=True)
    for ri, rdata in enumerate(rows):
        style_row(tbl.rows[ri + 1], rdata, is_header=False)

    p_sp = doc.add_paragraph(style="Normal")
    p_sp.paragraph_format.first_line_indent = Cm(0)
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(4)
    return tbl

def add_cover_line(doc, text, size=14, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.CENTER, sb=0, sa=4):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.25
    p.paragraph_format.space_before = Pt(sb)
    p.paragraph_format.space_after = Pt(sa)
    r = p.add_run(text)
    set_run_font(r, size=size, bold=bold, italic=italic)
    return p

def build():
    doc = docx.Document()
    configure_styles(doc)

    # ================= SECTION 1: COVER PAGES (NO PAGE NUMBERS) =================
    sec1 = doc.sections[0]
    setup_a4_margins(sec1)
    add_cover_borders(sec1)

    # Cover 1 (Mau 1)
    add_cover_line(doc, "ĐẠI HỌC THÁI NGUYÊN", size=14, bold=False, sa=2)
    add_cover_line(doc, "TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG", size=14, bold=True, sa=2)
    add_cover_line(doc, "KHOA CÔNG NGHỆ THÔNG TIN", size=13, bold=True, sa=36)

    add_cover_line(doc, "Đinh Gia Bảo · Trần Đặng Công Tâm", size=14, bold=True, sa=48)

    add_cover_line(doc, "BÁO CÁO BÀI TẬP LỚN", size=16, bold=True, sa=10)
    add_cover_line(doc, "NGHIÊN CỨU MÃ ĐỘC MACRO TRONG TÀI LIỆU OFFICE:\nCƠ CHẾ PHÁT TÁN, THỰC NGHIỆM KIỂM SOÁT VÀ\nPHƯƠNG ÁN ỨNG PHÓ SỰ CỐ", size=17, bold=True, sa=64)

    add_cover_line(doc, "HỌC PHẦN: KIỂM THỬ XÂM NHẬP MẠNG", size=14, bold=True, sa=4)
    add_cover_line(doc, "LỚP: ATTT K23A", size=13, bold=False, sa=120)

    add_cover_line(doc, "THÁI NGUYÊN, NĂM 2026", size=13, bold=True, sa=0)

    doc.add_page_break()

    # Cover 2 (Mau 2 - Bia lot)
    add_cover_line(doc, "ĐẠI HỌC THÁI NGUYÊN", size=14, bold=False, sa=2)
    add_cover_line(doc, "TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN VÀ TRUYỀN THÔNG", size=14, bold=True, sa=2)
    add_cover_line(doc, "KHOA CÔNG NGHỆ THÔNG TIN", size=13, bold=True, sa=48)

    add_cover_line(doc, "BÁO CÁO BÀI TẬP LỚN", size=16, bold=True, sa=6)
    add_cover_line(doc, "Học phần: Kiểm thử xâm nhập mạng", size=14, bold=True, sa=32)

    add_cover_line(doc, "Đề tài:", size=13, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sa=4)
    add_cover_line(doc, "NGHIÊN CỨU MÃ ĐỘC MACRO TRONG TÀI LIỆU OFFICE:\nCƠ CHẾ PHÁT TÁN, THỰC NGHIỆM KIỂM SOÁT VÀ PHƯƠNG ÁN ỨNG PHÓ SỰ CỐ", size=15, bold=True, sa=48)

    # Student & instructor info table (borderless)
    info_tbl = doc.add_table(rows=4, cols=2)
    info_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    info_rows = [
        ("Sinh viên thực hiện 1:", "Đinh Gia Bảo  (MSSV: dtc245220019)"),
        ("Sinh viên thực hiện 2:", "Trần Đặng Công Tâm  (MSSV: dtc245220005)"),
        ("Lớp:", "ATTT K23A"),
        ("Giảng viên hướng dẫn:", "ThS. Vũ Việt Dũng"),
    ]
    for ri, (k, v) in enumerate(info_rows):
        c0, c1 = info_tbl.rows[ri].cells[0], info_tbl.rows[ri].cells[1]
        c0.width, c1.width = Cm(6.0), Cm(9.5)
        for c, txt, b in ((c0, k, True), (c1, v, False)):
            tcPr = c._tc.get_or_add_tcPr()
            tcPr.append(parse_xml(f'<w:tcBorders {nsdecls("w")}><w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/><w:right w:val="none"/></w:tcBorders>'))
            p = c.paragraphs[0]
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            r = p.add_run(txt)
            set_run_font(r, size=13, bold=b)

    add_cover_line(doc, "", size=13, sa=80)
    add_cover_line(doc, "THÁI NGUYÊN, NĂM 2026", size=13, bold=True, sa=0)

    # ================= SECTION 2: FRONT MATTER (ROMAN PAGE NUMBERS) =================
    sec2 = doc.add_section(WD_SECTION.NEW_PAGE)
    setup_a4_margins(sec2)
    add_page_number_footer(sec2, num_format="lowerRoman", restart_at_1=True)

    # Loi cam on
    add_unnumbered_h1(doc, "LỜI CẢM ƠN", page_break=False)
    add_p(doc, "Trong quá trình học tập và thực hiện bài tập lớn học phần Kiểm thử xâm nhập mạng với đề tài \"Nghiên cứu mã độc Macro trong tài liệu Office: Cơ chế phát tán, thực nghiệm kiểm soát và phương án ứng phó sự cố\", nhóm sinh viên thực hiện xin gửi lời cảm ơn chân thành tới Ban Giám hiệu Trường Đại học Công nghệ Thông tin và Truyền thông – Đại học Thái Nguyên cùng các thầy, cô giáo Khoa Công nghệ thông tin đã tạo điều kiện thuận lợi về môi trường học tập và tài liệu tham khảo.")
    add_p(doc, "Đặc biệt, nhóm xin bày tỏ lòng biết ơn sâu sắc tới ThS. Vũ Việt Dũng, giảng viên trực tiếp giảng dạy và hướng dẫn học phần, đã định hướng phương pháp tiếp cận an toàn, chuẩn hóa cấu trúc báo cáo khoa học và góp ý chi tiết giúp nhóm hoàn thiện nội dung lý thuyết, mô hình thực nghiệm cô lập cũng như quy trình ứng phó sự cố.")
    add_p(doc, "Do điều kiện thời gian và giới hạn thiết bị thực hành, báo cáo khó tránh khỏi những thiếu sót nhất định. Nhóm rất mong nhận được ý kiến đóng góp của thầy để hoàn thiện hơn nữa kiến thức chuyên môn và kỹ năng kiểm thử an toàn thông tin.")

    # Muc luc
    add_unnumbered_h1(doc, "MỤC LỤC", page_break=True)
    add_toc_field(doc, 'TOC \\o "1-3" \\h \\z \\u', "[Nhấn Ctrl+A rồi nhấn F9 trong Microsoft Word để cập nhật Mục lục tự động]")

    # Danh muc tu viet tat
    add_unnumbered_h1(doc, "DANH MỤC CÁC TỪ VIẾT TẮT", page_break=True)
    abbr_rows = [
        ("ASR", "Attack Surface Reduction", "Giảm thiểu bề mặt tấn công"),
        ("ATTT", "An toàn thông tin", "Lĩnh vực bảo đảm an ninh thông tin"),
        ("CIA", "Confidentiality – Integrity – Availability", "Tam giác Bí mật – Toàn vẹn – Sẵn sàng"),
        ("COM", "Component Object Model", "Mô hình đối tượng thành phần trên Windows"),
        ("DKIM", "DomainKeys Identified Mail", "Cơ chế xác thực thư điện tử bằng chữ ký số"),
        ("HTTPS", "Hypertext Transfer Protocol Secure", "Giao thức truyền tải siêu văn bản an toàn"),
        ("IoC", "Indicator of Compromise", "Chỉ báo dấu hiệu xâm phạm hệ thống"),
        ("KB", "Knowledge Base", "Mã định danh bản vá của Microsoft"),
        ("MotW", "Mark of the Web", "Nhãn đánh dấu tệp tải xuống từ vùng Internet"),
        ("MXH", "Mạng xã hội", "Nền tảng truyền thông xã hội trực tuyến"),
        ("NIST", "National Institute of Standards and Technology", "Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ"),
        ("OLE2", "Object Linking and Embedding 2", "Định dạng lưu trữ cấu trúc hợp phần của Microsoft"),
        ("SHA-256", "Secure Hash Algorithm 256-bit", "Hàm băm mật mã kiểm tra toàn vẹn dữ liệu"),
        ("SPF", "Sender Policy Framework", "Cơ chế xác thực máy chủ gửi thư điện tử"),
        ("TLS", "Transport Layer Security", "Giao thức bảo mật tầng truyền tải"),
        ("VBA", "Visual Basic for Applications", "Ngôn ngữ kịch bản nhúng trong Microsoft Office"),
        ("VM", "Virtual Machine", "Máy ảo cô lập phục vụ thực nghiệm"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 0.1. Danh mục các từ và cụm từ viết tắt sử dụng trong báo cáo",
        ["Từ viết tắt", "Thuật ngữ đầy đủ", "Nghĩa tiếng Việt / Giải thích"],
        abbr_rows,
        col_widths_cm=[3.2, 6.3, 6.0],
        font_size=11.5
    )

    # Danh muc bang bieu (own page)
    add_unnumbered_h1(doc, "DANH MỤC BẢNG BIỂU", page_break=True)
    add_toc_field(doc, 'TOC \\h \\z \\t "Caption Table,1"', "[Nhấn Ctrl+A rồi nhấn F9 trong Microsoft Word để cập nhật Danh mục bảng biểu]")

    # Danh muc hinh ve (own page)
    add_unnumbered_h1(doc, "DANH MỤC HÌNH VẼ", page_break=True)
    add_toc_field(doc, 'TOC \\h \\z \\t "Caption,1"', "[Nhấn Ctrl+A rồi nhấn F9 trong Microsoft Word để cập nhật Danh mục hình vẽ]")

    # Loi mo dau
    add_unnumbered_h1(doc, "LỜI MỞ ĐẦU", page_break=True)
    add_p(doc, "Trong bối cảnh chuyển đổi số, bộ công cụ Microsoft Office giữ vai trò trung tâm trong trao đổi dữ liệu hành chính, tài chính và học thuật. Song song với lợi ích tự động hóa nghiệp vụ thông qua ngôn ngữ Visual Basic for Applications (VBA), các tài liệu hỗ trợ macro như .xlsm và .docm thường xuyên bị lợi dụng làm phương tiện phát tán mã độc qua thư điện tử và mạng xã hội. Đề tài được lựa chọn nhằm làm rõ bản chất kỹ thuật của mã độc macro, cơ chế phòng vệ nhiều lớp của hệ điều hành và Office, đồng thời xây dựng quy trình ứng phó sự cố chuẩn mực.")
    add_p(doc, "Mục tiêu nghiên cứu và thực nghiệm của nhóm gồm: (1) hệ thống hóa khái niệm, lịch sử, phân loại và tác động theo tam giác CIA của hai hướng tấn công trọng tâm qua thư điện tử và mạng xã hội; (2) thiết kế môi trường thử nghiệm an toàn kết hợp mô phỏng ngoại tuyến và máy ảo cô lập sử dụng mẫu macro lành tính gọi thủ công; và (3) đề xuất bộ phương án xử lý, khôi phục sự cố đối xứng 1–1 theo khung NIST SP 800-61 Rev. 3. Toàn bộ hoạt động thực nghiệm tuân thủ nguyên tắc trung thực học thuật, không phát sinh mã độc thật và phân tách rạch ròi giữa kết quả mô phỏng, kết quả quan sát thực tế và các ca còn thiếu điều kiện.")
    add_p(doc, "Báo cáo được bố cục thành ba chương bám sát 10 tiêu chí đánh giá của học phần Kiểm thử xâm nhập mạng như tổng hợp trong Bảng 0.2.")

    criterias = [
        ("Tiêu chí 1", "Tổng quan tấn công mã độc Macro qua Thư điện tử", "1,0 điểm", "Chương 1 – Mục 1.1.1"),
        ("Tiêu chí 2", "Tổng quan tấn công mã độc Macro qua Mạng xã hội & lây lan mẫu Office", "1,0 điểm", "Chương 1 – Mục 1.2.1"),
        ("Tiêu chí 3", "Các dạng tấn công mã độc Macro qua Thư điện tử", "1,0 điểm", "Chương 1 – Mục 1.1.2"),
        ("Tiêu chí 4", "Các dạng tấn công qua Mạng xã hội và lạm dụng VBA", "1,0 điểm", "Chương 1 – Mục 1.2.2"),
        ("Tiêu chí 5", "Mô phỏng tiếp nhận qua Email (E1) và Mạng xã hội (S1)", "1,0 điểm", "Chương 2 – Mục 2.2"),
        ("Tiêu chí 6", "Mô phỏng kiểm soát thực thi Macro VBA trên Excel (T0, T1, T2)", "1,0 điểm", "Chương 2 – Mục 2.3"),
        ("Tiêu chí 7", "Kiểm chứng phòng vệ nền tảng (U1) và mã hóa tệp Word (K1)", "1,0 điểm", "Chương 2 – Mục 2.4"),
        ("Tiêu chí 8", "Phương án xử lý sự cố tiếp nhận tài liệu qua Email & Mạng xã hội", "1,0 điểm", "Chương 3 – Mục 3.2"),
        ("Tiêu chí 9", "Phương án xử lý sự cố phát hiện/nghi ngờ thực thi Macro VBA", "1,0 điểm", "Chương 3 – Mục 3.3"),
        ("Tiêu chí 10", "Phương án xử lý thiếu cập nhật nền tảng & bảo vệ dữ liệu tài liệu", "1,0 điểm", "Chương 3 – Mục 3.4"),
        ("TỔNG CỘNG", "10 tiêu chí đánh giá toàn diện", "10,0 điểm", "3 Chương chính"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 0.2. Bảng đối chiếu 10 tiêu chí đánh giá với cấu trúc 3 chương của báo cáo",
        ["STT Tiêu chí", "Nội dung tiêu chí chấm", "Trọng số", "Vị trí trong báo cáo"],
        criterias,
        col_widths_cm=[2.8, 7.2, 2.2, 3.3],
        font_size=11.0
    )

    # ================= SECTION 3: MAIN CONTENT (ARABIC PAGE NUMBERS FROM 1) =================
    sec3 = doc.add_section(WD_SECTION.NEW_PAGE)
    setup_a4_margins(sec3)
    add_page_number_footer(sec3, num_format="decimal", restart_at_1=True)

    # ==================== CHƯƠNG 1 ====================
    add_chapter(doc, 1, "CƠ SỞ LÝ THUYẾT VÀ PHÂN LOẠI TẤN CÔNG MÃ ĐỘC MACRO")
    add_p(doc, "Chương 1 trình bày hệ thống cơ sở lý thuyết từ tổng quan về tấn công mã độc nói chung đến chuyên sâu về mã độc gắn với tài liệu Microsoft Office (mã độc macro), tập trung vào hai hướng tấn công trọng tâm gồm phát tán qua thư điện tử và phát tán qua mạng xã hội kèm cơ chế lây lan qua mẫu tài liệu. Mọi phân tích tuân thủ góc nhìn phòng vệ, gắn kết bối cảnh lịch sử với kiến trúc kiểm soát hiện đại của hệ điều hành Windows và Microsoft Office.")

    add_p(doc, "Mã độc (Malware – Malicious Software) là thuật ngữ chỉ bất kỳ chương trình hoặc đoạn mã nào được thiết kế nhằm thực hiện hành vi trái phép, xâm phạm tính bí mật, tính toàn vẹn hoặc tính sẵn sàng của hệ thống thông tin mà không có sự đồng thuận hợp lệ của chủ sở hữu [2], [6]. Đặc điểm chung của các cuộc tấn công bằng mã độc gồm tính ẩn danh hoặc ngụy trang, khả năng lợi dụng điểm yếu kỹ thuật hoặc sơ hở nhận thức của người dùng để xâm nhập, cơ chế duy trì tồn tại hoặc lan truyền, và tạo ra tác động dây chuyền từ máy trạm đơn lẻ tới hạ tầng mạng tổ chức [2], [12].", bold_prefix="Tổng quan về tấn công mã độc: ")
    add_p(doc, "Dựa trên cơ chế tồn tại, phương thức phát tán và mục tiêu tác hại, các chuyên gia an toàn thông tin phân chia mã độc thành năm họ kinh điển gồm Virus, Worm (sâu máy tính), Trojan Horse (ngựa thành Troy), Ransomware (mã độc tống tiền) và Spyware (phần mềm gián điệp). Bảng 1.1 hệ thống hóa đặc trưng hành vi, tác hại và mối liên hệ phòng vệ của năm họ mã độc này đối với đề tài mã độc Macro.")

    malware_5 = [
        ("Virus", "Gắn mã vào tệp chủ hoặc mẫu tài liệu, cần thao tác mở tệp để kích hoạt và lây lan sang tệp khác [2]", "Làm sai lệch cấu trúc, hỏng mẫu chuẩn hoặc phá hoại toàn vẹn dữ liệu", "Virus Macro (WM/Concept 1995) lây qua mẫu dùng chung Normal.dot [2]"),
        ("Worm (Sâu máy tính)", "Tự động nhân bản và phát tán độc lập qua mạng hoặc danh bạ mà không cần ký sinh tệp nhị phân [3]", "Gây bão lưu lượng, làm nghẽn băng thông và tê liệt máy chủ dịch vụ", "Sâu thư điện tử qua Macro (Melissa 1999) tự gửi qua Outlook [3]"),
        ("Trojan Horse (Ngựa thành Troy)", "Ngụy trang dưới dạng tệp hoặc công cụ hợp pháp để đánh lừa người dùng tự kích hoạt [4]", "Chiếm quyền thao tác trong phiên người dùng, mở đường cho tác vụ ngầm", "Tệp .xlsm/.docm giả mạo hóa đơn, bảng lương nhử bật Enable Content"),
        ("Ransomware (Mã độc tống tiền)", "Mã hóa trái phép dữ liệu hoặc khóa quyền truy cập hệ thống rồi đòi tiền chuộc [9], [12]", "Mất tính sẵn sàng (Availability), tê liệt hoạt động nghiệp vụ", "Sử dụng tài liệu Office chứa Macro làm điểm chạm ban đầu tải trình mã hóa"),
        ("Spyware (Phần mềm gián điệp)", "Thu thập lén lút thông tin đăng nhập, thao tác bàn phím hoặc nội dung tài liệu nhạy cảm", "Xâm phạm nghiêm trọng tính bí mật (Confidentiality), rò rỉ dữ liệu", "Macro độc hại trích xuất tệp cục bộ hoặc cấu hình người dùng"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 1.1. Phân loại năm họ mã độc phổ biến, hành vi đặc trưng và liên hệ với mã độc Macro",
        ["Họ mã độc", "Đặc điểm và cơ chế hoạt động", "Tác hại chính (CIA)", "Liên hệ đề tài mã độc Macro"],
        malware_5,
        col_widths_cm=[3.2, 4.4, 3.8, 4.1],
        font_size=10.5
    )
    add_p(doc, "Như tổng hợp tại Bảng 1.1, mã độc Macro không tách rời khỏi bức tranh mã độc chung mà đóng vai trò phương tiện mang hoặc điểm khởi phát cho nhiều họ tấn công khác nhau tùy theo mục đích kịch bản VBA bên trong. Trên cơ sở tổng quan đó, các mục 1.1 và 1.2 đi sâu phân tích hai hướng phát tán trọng tâm qua thư điện tử và mạng xã hội.")

    # 1.1
    add_h2(doc, "1.1. Nghiên cứu về tấn công phát tán mã độc Macro qua Thư điện tử")
    add_h3(doc, "1.1.1. Tổng quan về tấn công mã độc Macro qua thư điện tử")
    add_p(doc, "Trong an toàn thông tin, mã độc gắn với tài liệu văn phòng là các đoạn mã thực thi trái phép hoặc gây hại được nhúng trực tiếp vào tệp dữ liệu nghiệp vụ thông qua ngôn ngữ kịch bản tích hợp Visual Basic for Applications (VBA). Khác với tệp chương trình nhị phân độc lập (.exe), mã độc macro ký sinh trên các định dạng quen thuộc như bảng tính Excel hoặc văn bản Word. Rủi ro không xuất phát từ phần dữ liệu hiển thị tĩnh mà phát sinh khi ứng dụng văn phòng đóng vai trò trình thông dịch để kích hoạt dự án kịch bản nhúng bên trong.", bold_prefix="Khái niệm và bản chất: ")
    add_p(doc, "Đặc điểm nhận diện nổi bật của nhóm mối đe dọa này gồm bốn yếu tố: (1) phụ thuộc môi trường chủ là ứng dụng Office và quyền hạn tài khoản người dùng đang đăng nhập; (2) giao thoa giữa tính năng tự động hóa hợp pháp và hành vi lạm dụng; (3) nhạy cảm với siêu dữ liệu nguồn gốc tệp như Mark of the Web (MotW) do hệ điều hành gắn khi tải từ vùng mạng ngoài [1]; và (4) thường đòi hỏi thao tác tương tác xác nhận của con người trước chốt chặn cảnh báo mặc định.", bold_prefix="Đặc điểm kỹ thuật: ")
    add_p(doc, "Bối cảnh lịch sử ghi nhận sự kiện sâu thư điện tử Melissa vào tháng 3 năm 1999 là cột mốc điển hình minh họa sức tàn phá của macro qua kênh thư điện tử [3]. Theo hồ sơ công bố của Cục Điều tra Liên bang Hoa Kỳ (FBI), Melissa lợi dụng kịch bản macro trong tài liệu Word để tự động truy cập sổ địa chỉ Outlook và phát tán bản sao tới 50 người nhận kế tiếp trên mỗi máy bị nhiễm [3]. Tốc độ nhân bản nhanh chóng làm quá tải hàng loạt máy chủ thư điện tử của doanh nghiệp và cơ quan chính phủ, buộc nhiều đơn vị phải tạm ngắt kết nối thư để khôi phục dịch vụ [3].", bold_prefix="Bối cảnh lịch sử (Melissa 1999): ")
    add_p(doc, "Chuỗi vận hành của tấn công macro qua thư điện tử bắt đầu từ việc tệp đính kèm (.xlsm, .docm) đi qua cổng lọc thư tới hộp thư người dùng. Khi người nhận tải tệp về đĩa cứng, Windows gắn luồng dữ liệu vùng bảo mật Zone.Identifier (MotW) để đánh dấu nguồn Internet, đồng thời dịch vụ Microsoft Defender thực hiện quét tĩnh [1], [6]. Khi tệp được mở bằng Office, Trust Center đọc thuộc tính MotW, trạng thái chữ ký số VBA và chính sách VBAWarnings để quyết định chặn thực thi mặc định hoặc cho phép chạy khi đáp ứng điều kiện tin cậy như minh họa tại Hình 1.1.", bold_prefix="Nguyên lý và cơ chế hoạt động: ")

    add_figure(doc, IMG_1_1, "Hình 1.1. Sơ đồ cơ chế tiếp nhận, đánh dấu nguồn và chốt chặn macro qua thư điện tử")
    add_p(doc, "Như thể hiện trên Hình 1.1, lớp kiểm soát Trust Center tạo ra sự phân nhánh rõ rệt: nếu tệp đến từ nguồn ngoài hoặc chưa được ký bởi nhà phát hành tin cậy, Office áp dụng Nhánh A để vô hiệu hóa VBA và hiển thị thanh cảnh báo; chỉ khi thỏa mãn chữ ký thuộc Trusted Publishers và có thao tác gọi hợp lệ (Nhánh B) thì trình thông dịch VBA mới thực thi lệnh trong phạm vi quyền người dùng hiện tại [1].")

    cia_rows = [
        ("Tính bí mật (Confidentiality)", "Đọc hoặc trích xuất trái phép tài liệu nhạy cảm trong thư mục làm việc của người dùng", "Mã hóa tệp Word (ca K1), phân quyền tối thiểu, kiểm soát kênh truyền TLS"),
        ("Tính toàn vẹn (Integrity)", "Tự ý sửa đổi công thức, biểu mẫu chuẩn hoặc chèn mã vào tệp dùng chung [2]", "Chặn macro chưa ký (ca T1), áp dụng chữ ký số Trusted Publishers (ca T2) [1]"),
        ("Tính sẵn sàng (Availability)", "Gây bão lưu lượng làm tê liệt máy chủ thư [3], khóa tệp hoặc treo ứng dụng trạm", "Cập nhật Defender và bản vá hệ thống (ca U1), lọc cổng thư, sao lưu sạch"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 1.2. Phân tích tác hại của mã độc Macro theo tam giác bảo mật CIA",
        ["Trục bảo mật CIA", "Biểu hiện tác động và mức độ nguy hiểm", "Lớp kiểm soát phòng vệ tương ứng"],
        cia_rows,
        col_widths_cm=[3.8, 6.2, 5.5],
        font_size=11.0
    )
    add_p(doc, "Bảng 1.2 cho thấy ba trục bảo mật CIA thường chịu tác động dây chuyền: một lỗ hổng ở khâu kiểm soát tính toàn vẹn tệp mẫu có thể kéo theo gián đoạn hạ tầng thư hoặc lộ lọt dữ liệu nếu thiếu đồng bộ giữa kiểm soát ứng dụng và sao lưu phục hồi [1], [3], [12].")

    add_h3(doc, "1.1.2. Các dạng tấn công mã độc Macro qua thư điện tử")
    add_p(doc, "Trên kênh thư điện tử, các kỹ thuật tấn công lợi dụng macro được phân nhóm theo mục tiêu tác động và hành vi triển khai sau khi vượt qua khâu tiếp nhận [1], [4]. Việc phân loại giúp quản trị viên xác định đúng chỉ báo nhận biết tại cổng thư lẫn máy trạm thay vì xử lý cảm tính.", bold_prefix="Phân loại biến thể phổ biến: ")

    email_types = [
        ("Sâu thư điện tử qua tài liệu", "Tự động đọc danh bạ trình khách thư để gửi hàng loạt bản sao tệp đính kèm [3]", "Lưu lượng thư ra tăng đột biến, tiêu đề lặp lại từ tài khoản nội bộ", "Giới hạn tần suất gửi, lọc tệp .xlsm/.docm tại cổng thư, ngắt phiên mạng"),
        ("Trojan giả mạo biểu mẫu nghiệp vụ", "Ngụy trang hóa đơn, bảng lương hoặc thông báo nhân sự để đánh lừa bật Enable Content [4]", "Miền gửi giả mạo, nội dung tạo áp lực khẩn cấp, tệp chưa có chữ ký số", "Xác minh qua kênh thứ hai, chặn macro nguồn Internet theo mặc định [1]"),
        ("Macro tải mã giai đoạn sau (Downloader)", "Khai thác VBA gọi công cụ hệ thống để tải thành phần bổ sung ở mức khái niệm", "Xuất hiện tiến trình con bất thường từ EXCEL.EXE hoặc WINWORD.EXE", "Quy tắc ASR chặn tiến trình con từ Office, giám sát Defender & Procmon [6]"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 1.3. Phân loại và đặc điểm nhận diện các dạng tấn công Macro qua thư điện tử",
        ["Dạng tấn công", "Cơ chế khai thác và mục tiêu", "Dấu hiệu nhận biết", "Biện pháp phòng chống ưu tiên"],
        email_types,
        col_widths_cm=[3.5, 4.3, 3.8, 3.9],
        font_size=10.5
    )
    add_p(doc, "Điểm chung của các dạng liệt kê tại Bảng 1.3 là đều phụ thuộc vào việc người nhận mở tệp và chấp nhận bỏ qua cảnh báo bảo mật. Khi duy trì chính sách khóa mặc định tại Trust Center kết hợp lọc định dạng ở cổng thư, bề mặt rủi ro của cả ba dạng đều bị triệt tiêu ngay trước giai đoạn thực thi [1], [4].")

    # 1.2
    add_h2(doc, "1.2. Nghiên cứu về tấn công phát tán mã độc Macro qua Mạng xã hội và lây lan qua mẫu tài liệu Office")
    add_h3(doc, "1.2.1. Tổng quan về tấn công qua mạng xã hội và lây lan mẫu tài liệu")
    add_p(doc, "Bên cạnh thư điện tử, các nền tảng mạng xã hội và ứng dụng nhắn tin tức thời trở thành kênh chia sẻ tài liệu học tập, làm việc nhóm phổ biến [5]. Do đặc thù hội thoại nhanh và tâm lý tin tưởng vào tài khoản quen biết, người nhận dễ bỏ qua bước kiểm tra phần mở rộng tệp hoặc nguồn lưu trữ trung gian [5]. Khác với thư điện tử doanh nghiệp có máy chủ trung tâm kiểm soát, lưu lượng mạng xã hội đi qua kết nối mã hóa TLS từ dịch vụ đám mây bên thứ ba về trực tiếp trình duyệt người dùng [5], [11].", bold_prefix="Khái niệm và bối cảnh xuất hiện: ")
    add_p(doc, "Cột mốc sớm nhất của nguy cơ lây lan qua mẫu tài liệu là virus WM/Concept xuất hiện năm 1995 [2]. Theo báo cáo tổng kết bảo mật của Microsoft, WM/Concept chứng minh macro nhúng trong tệp văn bản có thể tự sao chép sang mẫu chuẩn dùng chung (Normal.dot) khi người dùng mở tài liệu, khiến mọi văn bản tạo mới sau đó đều mang theo mã không mong muốn [2]. Dù không mang tải trọng phá hủy nặng nề, sự cố này làm sai lệch chuẩn tài liệu và đặt nền móng cho sự ra đời của kiến trúc phân tách định dạng Open XML.", bold_prefix="Lịch sử WM/Concept (1995) và cơ chế định dạng: ")
    add_p(doc, "Từ thế hệ Office Open XML, Microsoft tách bạch rõ tệp thuần dữ liệu (.xlsx, .docx) với tệp hỗ trợ chứa dự án VBA (.xlsm, .docm) [1]. Tệp .xlsx hoàn toàn không có khả năng lưu trữ macro (cơ sở thiết kế ca đối chứng T0), trong khi tệp .xlsm lưu dự án mã tại phần thành phần xl/vbaProject.bin và chịu sự kiểm soát nghiêm ngặt của Trust Center (cơ sở cho ca T1 và T2) như đối chiếu ở Bảng 1.4.", bold_prefix="Phân tách định dạng Open XML: ")

    fmt_rows = [
        (".xlsx / .docx (Ca đối chứng T0)", "Không hỗ trợ lưu trữ dự án VBA", "Mở dưới dạng dữ liệu tĩnh thuần túy, không phát sinh thực thi macro"),
        (".xlsm / .docm chưa ký nguồn ngoài (Ca T1)", "Có chứa xl/vbaProject.bin", "Kích hoạt thanh cảnh báo và bị chặn thực thi mặc định theo chính sách [1]"),
        (".xlsm / .docm đã ký số (Ca T2)", "Có dự án VBA kèm chữ ký số hợp lệ", "Chỉ cho phép chạy khi chứng thư thuộc Trusted Publishers đã phê duyệt [1]"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 1.4. Phân tách khả năng lưu trữ VBA và hành vi kiểm soát theo định dạng Office",
        ["Định dạng / Trạng thái tệp", "Khả năng chứa mã VBA", "Hành vi kiểm soát dự kiến của Office"],
        fmt_rows,
        col_widths_cm=[4.5, 4.5, 6.5],
        font_size=11.0
    )
    add_p(doc, "Như trình bày ở Bảng 1.4, việc chuyển đổi các biểu mẫu nghiệp vụ không cần tự động hóa sang định dạng .xlsx/.docx là giải pháp kỹ thuật đơn giản nhưng triệt để nhất để loại bỏ hoàn toàn bề mặt tấn công VBA. Đối với các tệp .xlsm/.docm bắt buộc sử dụng, hai kênh tiếp nhận Email (E1) và Mạng xã hội (S1) cùng hội tụ về một điểm kiểm soát thống nhất tại máy trạm như minh họa ở Hình 1.2.")

    add_figure(doc, IMG_1_2, "Hình 1.2. Sơ đồ hai kênh phát tán Email (E1) và Mạng xã hội (S1) hội tụ tại Office cùng nhánh nguy cơ lan truyền")
    add_p(doc, "Hình 1.2 làm rõ hai điểm cốt lõi: thứ nhất, dù giao thức truyền tải mạng xã hội được bảo vệ bởi HTTPS/TLS [11], TLS chỉ bảo mật đường truyền chống nghe lén chứ không làm sạch mã độc bên trong tệp; thứ hai, nếu tài liệu chưa kiểm chứng bị chia sẻ lại trong nhóm chat hoặc chuyển tiếp qua danh bạ, phạm vi phơi nhiễm tăng nhanh và đòi hỏi quy trình cô lập ở Chương 3.")

    add_h3(doc, "1.2.2. Các dạng tấn công qua mạng xã hội và biến thể lạm dụng VBA")
    add_p(doc, "Từ thực tiễn phân tích, nhóm hệ thống hóa ba dạng phổ biến trên kênh mạng xã hội và môi trường cộng tác tài liệu: (1) phát tán qua tài khoản quen bị chiếm quyền điều khiển nhằm vượt qua sự cảnh giác tự nhiên của nạn nhân [5]; (2) sử dụng liên kết rút gọn hoặc kho lưu trữ đám mây công cộng để che khuất phần mở rộng .xlsm/.docm cho tới khi tệp được tải xuống đĩa [5]; và (3) lạm dụng ranh giới tự động hóa hợp pháp bằng cách gắn mã vào sự kiện tự chạy (Auto_Open / Workbook_Open) thay vì chỉ định gọi thủ công như macro nghiệp vụ chuẩn.", bold_prefix="Đặc điểm các biến thể: ")
    add_p(doc, "Dấu hiệu nhận diện chung gồm văn phong tin nhắn khác thường, đường dẫn chia sẻ ngoài bối cảnh công việc, tệp tải về mang đuôi hỗ trợ macro nhưng không có chữ ký số từ tổ chức phát hành tin cậy. Biện pháp đối phó trọng tâm là tách rời thao tác tải và mở tệp, xác minh trực tiếp ngoài nền tảng và dùng tính năng báo cáo vi phạm của mạng xã hội [5].")

    # 1.3
    add_h2(doc, "1.3. Tổng hợp so sánh hai loại hình tấn công và ma trận phòng vệ")
    add_h3(doc, "1.3.1. Bảng so sánh kênh thư điện tử và kênh mạng xã hội")
    cmp_rows = [
        ("Mục tiêu khai thác", "Tận dụng quy trình trao đổi thư nghiệp vụ để gửi tệp đính kèm [4]", "Tận dụng hội thoại nhanh, tin cậy cá nhân hoặc liên kết chia sẻ nhóm [5]"),
        ("Khả năng lọc ở lớp mạng biên", "Cao: lọc phần mở rộng, kiểm tra SPF/DKIM, cách ly tại cổng thư [4]", "Hạn chế: lưu lượng đi qua TLS trực tiếp tới dịch vụ đám mây ngoài [5], [11]"),
        ("Dấu vết siêu dữ liệu", "Lưu giữ tiêu đề thư, địa chỉ máy chủ gửi và tên tệp đính kèm rõ ràng", "Thường bị che khuất qua liên kết rút gọn hoặc kho lưu trữ trung gian [5]"),
        ("Điểm hội tụ phòng vệ đầu cuối", "MotW, Microsoft Defender và Office Trust Center tại máy trạm [1], [6]", "MotW, Microsoft Defender và Office Trust Center tại máy trạm [1], [6]"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 1.5. So sánh bề mặt rủi ro và năng lực kiểm soát giữa kênh Thư điện tử (E1) và Mạng xã hội (S1)",
        ["Tiêu chí đối chiếu", "Kênh Thư điện tử (E1)", "Kênh Mạng xã hội (S1)"],
        cmp_rows,
        col_widths_cm=[3.8, 5.8, 5.9],
        font_size=11.0
    )
    add_p(doc, "Bảng 1.5 chỉ ra rằng kênh mạng xã hội khó kiểm soát tại lớp mạng biên hơn so với thư điện tử tổ chức, do đó vai trò của chốt chặn tại thiết bị đầu cuối (Microsoft Defender, bản vá hệ thống, chính sách Trust Center) và nhận thức xác minh ngoài kênh của người dùng mang tính quyết định [1], [5], [6].")

    add_h3(doc, "1.3.2. Ma trận vòng đời rủi ro và nguyên tắc chống suy diễn trong kiểm thử")
    life_rows = [
        ("1. Tiếp cận qua kênh truyền", "Tệp .xlsm/.docm gửi ngoài dự kiến hoặc từ liên kết lạ [4], [5]", "Lọc cổng thư, xác minh kênh thứ hai, báo cáo trên nền tảng"),
        ("2. Hiện diện trên ổ đĩa", "Tệp mang nhãn nguồn Internet (Zone.Identifier / MotW) [1]", "Microsoft Defender quét thời gian thực ngay khi ghi đĩa (Ca U1) [6]"),
        ("3. Mở tài liệu trong Office", "Xuất hiện thanh cảnh báo chặn macro hoặc Protected View [1]", "Trust Center giữ trạng thái khóa (Ca T1), chỉ duyệt chữ ký tin cậy [1]"),
        ("4. Nghi ngờ tác động hệ thống", "Thay đổi dữ liệu ngoài ý muốn hoặc tiến trình con bất thường [12]", "Cô lập mạng, thu giữ mẫu + SHA-256, khôi phục snapshot sạch [12]"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 1.6. Ma trận liên kết vòng đời mối đe dọa với dấu hiệu nhận biết và điểm chặn phòng vệ",
        ["Giai đoạn rủi ro", "Dấu hiệu nhận biết kỹ thuật & nghiệp vụ", "Điểm chặn phòng vệ tương ứng"],
        life_rows,
        col_widths_cm=[3.8, 5.8, 5.9],
        font_size=11.0
    )
    add_p(doc, "Bảng 1.6 đồng thời làm căn cứ thiết lập kỷ luật diễn giải bắt buộc cho Chương 2: tuyệt đối không suy ra mã độc đã thực thi chỉ từ sự tồn tại của tệp .xlsm trên đĩa hay từ sự xuất hiện của thanh cảnh báo bảo mật (thanh cảnh báo là bằng chứng hệ thống đang chặn thành công, không phải bằng chứng bị xâm phạm) [1].")

    # ==================== CHƯƠNG 2 ====================
    add_chapter(doc, 2, "XÂY DỰNG MÔI TRƯỜNG VÀ MÔ PHỎNG TẤN CÔNG")
    add_p(doc, "Chương 2 trình bày thiết kế kiến trúc phòng thí nghiệm cô lập, quy trình chuẩn bị bộ mẫu lành tính và kết quả triển khai ba nhóm mô phỏng tương ứng Tiêu chí 5, 6, 7. Để giữ nguyên kỷ luật khoa học, báo cáo phân tách rõ minh chứng trình duyệt ngoại tuyến (E1, S1), kết quả thực tế thu được trên máy ảo cô lập (U1, ISO, T0, T1 kèm nhật ký Process Monitor và K1 với đầy đủ ảnh chụp cùng mã băm SHA-256), và trạng thái trung thực của ca T2 là Chưa thực nghiệm — thiếu chữ ký VBA được phê duyệt.")

    # 2.1
    add_h2(doc, "2.1. Thiết kế môi trường thử nghiệm (Lab) và công cụ sử dụng")
    add_h3(doc, "2.1.1. Mô hình kiến trúc hệ thống Lab cô lập và quy ước ký hiệu")
    add_p(doc, "Hệ thống thử nghiệm được xây dựng trên máy chủ vật lý cài đặt VMware Workstation, tách biệt hoàn toàn hai nhánh trình bày: Nhánh 1 sử dụng trình duyệt Chrome ngoại tuyến để trình diễn hai kênh tiếp nhận E1 và S1 (dữ liệu hư cấu, không kết nối mạng); Nhánh 2 sử dụng máy ảo Windows 10 Pro 22H2 (Build 19045.2965, x64) cài đặt Microsoft Office 16.0.20326.20318 (O365HomePremRetail, x86) và Microsoft Defender làm môi trường kiểm chứng kỹ thuật sau khi cô lập hoàn toàn Ethernet0, Shared Folders và lưu snapshot sạch SNAP_ISOLATED_CLEAN. Kiến trúc tổng thể được minh họa tại Hình 2.1 và bằng chứng cô lập thực tế tại Hình 2.2.")

    add_figure(doc, IMG_2_1, "Hình 2.1. Kiến trúc hệ thống thử nghiệm cô lập (Lab) và phân tách kênh trình diễn")
    add_p(doc, "Ghi nhận độ lệch môi trường [DEV] minh bạch theo thiết kế: kế hoạch ban đầu dự kiến sử dụng Windows 11, tuy nhiên máy ảo thực tế sẵn có trên VMware là Windows 10 Pro 22H2 (Build 19045.2965). Sự thay đổi này đã được cập nhật đồng bộ vào kịch bản, biên bản và thông số kỹ thuật tại Bảng 2.1.")

    env_rows = [
        ("Hypervisor & Máy ảo", "VMware Workstation · VM Windows 10 x64 (2 vCPU, 2048 MB RAM)"),
        ("Hệ điều hành máy ảo", "Windows 10 Pro 22H2 (Build 19045.2965)"),
        ("Bộ ứng dụng Office", "Microsoft Office 16.0.20326.20318 (O365HomePremRetail, nền tảng x86)"),
        ("Bảo vệ nền tảng (U1)", "Microsoft Defender (Real-Time ON, chữ ký 1.463.651.0, Engine 1.1.26100.4)"),
        ("Cô lập & Snapshot sạch", "Ethernet0=Disabled/Not Present, SharedFolders disabled · SNAP_ISOLATED_CLEAN"),
        ("Công cụ kiểm chứng", "PowerShell Get-FileHash (SHA-256), Sysinternals Process Monitor (Procmon.exe)"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 2.1. Thông số cấu hình môi trường thử nghiệm thực tế trên máy ảo",
        ["Thành phần hệ thống", "Thông số xác minh thực tế"],
        env_rows,
        col_widths_cm=[5.2, 10.3],
        font_size=11.0
    )

    add_figure(doc, IMG_ISO, "Hình 2.2. Minh chứng cô lập VM (Ethernet0 Disabled) và chính sách VBAWarnings=2, AccessVBOM=0 trước khi chạy mẫu")
    add_p(doc, "Hình 2.2 xác nhận trước khi thực thi các ca T0, T1 và K1 trong phiên RUN_20261219_02, máy ảo đã ngắt hoàn toàn card mạng ảo (Ethernet0=Disabled / Not Present), giữ nguyên khóa bảo vệ VBAWarnings = 2 và AccessVBOM = 0, đồng thời đã lưu mốc snapshot sạch SNAP_ISOLATED_CLEAN.")

    sym_rows = [
        ("[SIM]", "Tình huống mô phỏng có nhãn", "Bối cảnh giả lập ngoại tuyến (E1, S1, K1) dùng dữ liệu hư cấu, không phát tán thật"),
        ("[EXP]", "Kết quả dự kiến theo lý thuyết", "Phản ứng kỳ vọng của Office/Windows dựa trên tài liệu Microsoft [1], giữ cố định làm mốc"),
        ("[OBS-ACTUAL]", "Quan sát thực nghiệm đã xác thực", "Dữ liệu, ảnh chụp hoặc log thu trực tiếp từ môi trường chạy thật kèm mã băm SHA-256"),
        ("[DEV]", "Độ lệch hoặc thiếu điều kiện", "Khác biệt so với kế hoạch gốc (như Win 10 thay Win 11, hoặc T2 thiếu chữ ký phê duyệt)"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 2.2. Hệ quy chiếu ký hiệu học thuật áp dụng trong thực nghiệm",
        ["Ký hiệu", "Phân loại", "Quy tắc ghi nhận trong báo cáo"],
        sym_rows,
        col_widths_cm=[2.8, 4.5, 8.2],
        font_size=11.0
    )

    add_h3(doc, "2.1.2. Cấu hình bộ tệp mẫu lành tính và công cụ giám sát")
    add_p(doc, "Để bảo đảm an toàn tuyệt đối, nhóm tự khởi tạo ba tệp mẫu lành tính lưu tại thư mục lab/mau/ và niêm phong mã băm SHA-256 trong lab/minh-chung/MANIFEST_SHA256.txt trước khi thử nghiệm. Cụ thể, mẫu macro-demo.xlsm chỉ chứa một thủ tục gọi thủ công (không dùng sự kiện tự chạy Workbook_Open hay Auto_Open) với mã VBA duy nhất như sau:")
    add_code(doc, 'Sub DemoMacro()\n    Worksheets("KIEMTHU").Range("B2").Value = "MACRO_DEMO_OK"\nEnd Sub')
    add_p(doc, "Trước mọi lượt thử, kiểm thử viên sử dụng lệnh PowerShell Get-FileHash để đối chiếu tính toàn vẹn của tệp mẫu đầu vào so với bảng niêm phong:")
    add_code(doc, 'Get-FileHash .\\macro-control.xlsx, .\\macro-demo.xlsm, .\\tai-lieu-gia-lap-k1.docx -Algorithm SHA256')

    sample_rows = [
        ("macro-control.xlsx (T0)", "Trang tính KIEMTHU, ô B2 trống, không chứa VBA", "0BF8571C02CA110CBF024D9AEF0D22C0C69BF9BF317B9C32DD1EF290A0F579C5"),
        ("macro-demo.xlsm (T1/T2)", "Trang tính KIEMTHU, ô B2 trống, thủ tục Sub DemoMacro() thủ công", "A36DA8F363366F4C8820B0A9EECC717C2619573C646E4ED6BA5BDF1F971D8132"),
        ("tai-lieu-gia-lap-k1.docx (K1)", "Dữ liệu giả lập K1, container mã hóa OLE2 (header D0-CF-11-E0)", "20A8919E7A1DCDD59B77298C9631C5B9646894CEB9CA45306E6A1AAE6BDC934F"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 2.3. Danh mục bộ tệp mẫu lành tính đã khởi tạo và mã băm SHA-256",
        ["Tên tệp và ca áp dụng", "Đặc điểm kỹ thuật kiểm chứng", "Mã băm SHA-256"],
        sample_rows,
        col_widths_cm=[4.2, 5.1, 6.2],
        font_size=10.0
    )

    # 2.2
    add_h2(doc, "2.2. Mô phỏng kịch bản tiếp nhận và phát tán tài liệu qua Email (E1) và Mạng xã hội (S1)")
    add_h3(doc, "2.2.1. Mục tiêu và thiết kế kịch bản ngoại tuyến")
    add_p(doc, "Kịch bản E1 và S1 nhằm tái hiện khâu tiếp nhận tài liệu đầu vào ở hai kênh phổ biến nhất mà không tạo lưu lượng mạng ngoài và không sử dụng nội dung lừa đảo thật. Màn hình mô phỏng lab/demo-email-mxh.html được gắn nhãn dữ liệu giả lập rõ ràng, chứa thông tin người gửi hư cấu, tệp đính kèm dạng chữ và các nút giải thích dấu hiệu nhận biết, hành động xác minh cũng như điểm hội tụ tại Office Trust Center.")
    add_h3(doc, "2.2.2. Các bước triển khai kiểm tra trên trình duyệt")
    add_p(doc, "Người trình bày mở trực tiếp tệp lab/demo-email-mxh.html bằng trình duyệt Google Chrome ở chế độ ngoại tuyến, kiểm tra khả năng hiển thị và điều hướng bằng bàn phím (Tab/Enter) trên ba kích thước màn hình 390 px, 768 px và 1440 px, đồng thời giám sát tab mạng để xác nhận 0 yêu cầu kết nối ra Internet.")
    add_h3(doc, "2.2.3. Kết quả thực tế và minh chứng thu được [OBS-ACTUAL]")
    add_p(doc, "Phép kiểm tra trình duyệt cho thấy cả hai nhánh E1 và S1 hoạt động ổn định, điều hướng chính xác giữa màn hình tiếp nhận, khung phân tích dấu hiệu và sơ đồ hội tụ sang ca T1. Hình 2.3 và Hình 2.4 là ảnh chụp minh chứng thực tế của hai nhánh.")

    add_figure(doc, IMG_E1, "Hình 2.3. Minh chứng ca E1 — Giao diện mô phỏng tiếp nhận tệp đính kèm qua thư điện tử")
    add_p(doc, "Từ Hình 2.3, người kiểm thử xác định được ba tín hiệu cảnh báo trên kênh thư điện tử gồm: tệp đính kèm đến ngoài dự kiến, phần mở rộng hỗ trợ macro và thiếu xác nhận ngữ cảnh công việc. Hành động chuẩn được chỉ dẫn là lưu thông tin thư, xác minh qua kênh liên lạc đã biết và báo cho đầu mối an toàn thông tin.")

    add_figure(doc, IMG_S1, "Hình 2.4. Minh chứng ca S1 — Giao diện mô phỏng tiếp nhận tài liệu chia sẻ qua mạng xã hội")
    add_p(doc, "Hình 2.4 minh họa tình huống chia sẻ tài liệu qua nhóm mạng xã hội: ngay cả khi tài khoản gửi có vẻ quen thuộc, người nhận vẫn phải xác minh độc lập với chủ tài khoản để loại trừ trường hợp tài khoản bị chiếm quyền, sử dụng chức năng báo cáo của nền tảng và không mở ngay tệp khi chưa kiểm chứng.")

    # 2.3
    add_h2(doc, "2.3. Mô phỏng kiểm soát thực thi Macro VBA trên bảng tính Excel (T0, T1, T2)")
    add_h3(doc, "2.3.1. Mục tiêu và thiết lập điều kiện kiểm soát")
    add_p(doc, "Chuỗi ca T0, T1 và T2 được thiết kế để kiểm chứng cơ chế phân biệt định dạng tệp và chính sách thực thi macro trong Microsoft Excel desktop: T0 dùng macro-control.xlsx làm mốc đối chứng không chứa VBA; T1 dùng macro-demo.xlsm trong trạng thái giữ nguyên chính sách chặn mặc định (VBAWarnings = 2, AccessVBOM = 0); T2 dự kiến kiểm chứng điều kiện cho phép chạy thủ công khi tệp có chữ ký số hợp lệ thuộc danh sách Trusted Publishers.")
    add_h3(doc, "2.3.2. Quy trình triển khai trên máy ảo cô lập và xử lý điều kiện chữ ký số")
    add_p(doc, "Trong phiên thực nghiệm RUN_20261219_02 lúc 18:36–18:38 UTC+7 ngày 19/12/2026 trên máy ảo Windows 10 x64 đã cô lập (SNAP_ISOLATED_CLEAN), nhóm chạy tuần tự T0 (macro-control.xlsx) và T1 (macro-demo.xlsm) dưới sự giám sát đồng thời của Sysinternals Process Monitor (lọc tiến trình EXCEL.EXE). Riêng đối với ca T2, vì lệnh PowerShell Set-AuthenticodeSignature không hỗ trợ Trust Provider cho định dạng .xlsm và thao tác ký qua VBA Editor chưa ghi được luồng DigitalSignature vào xl/vbaProject.bin trong phiên chuẩn bị, nhóm tuân thủ nguyên tắc không hạ thấp chính sách bảo mật Windows/Office và không cấp quyền tin cậy mới, dừng thử ký và giữ nguyên trạng thái T2 là Chưa thực nghiệm — thiếu chữ ký VBA được phê duyệt.")
    add_h3(doc, "2.3.3. Kết quả thực nghiệm T0, T1 [OBS-ACTUAL] và phân tích nhật ký Process Monitor")
    add_p(doc, "Kết quả quan sát trực tiếp trên giao diện Microsoft Excel xác nhận đúng giả thuyết thiết kế: ở ca T0 (Hình 2.5), tệp macro-control.xlsx mở bình thường, không có thanh cảnh báo macro và ô KIEMTHU!B2 trống. Ở ca T1 (Hình 2.6), ngay khi mở macro-demo.xlsm, Excel hiển thị thanh cảnh báo màu vàng SECURITY WARNING: Macros have been disabled kèm nút Enable Content; nhóm giữ nguyên trạng thái chặn (không bấm Enable Content), kiểm tra xác nhận ô KIEMTHU!B2 vẫn trống hoàn toàn.")

    add_figure(doc, IMG_T0, "Hình 2.5. Minh chứng ca T0 — Mở macro-control.xlsx trên VM cô lập, không cảnh báo macro và ô KIEMTHU!B2 trống")
    add_p(doc, "Hình 2.5 đóng vai trò mốc đối chứng sạch cho thấy tệp .xlsx chuẩn không kích hoạt cơ chế cảnh báo nội dung động của Office Trust Center và không làm thay đổi ô dữ liệu B2.")

    add_figure(doc, IMG_T1, "Hình 2.6. Minh chứng ca T1 — Mở macro-demo.xlsm bị thanh cảnh báo SECURITY WARNING chặn mặc định, ô KIEMTHU!B2 trống")
    add_p(doc, "Hình 2.6 chứng minh chính sách VBAWarnings = 2 đang hoạt động hiệu quả: dù tệp chứa thành phần macro VBA, mã vẫn bị chặn thực thi hoàn toàn cho đến khi có tương tác kích hoạt rõ ràng từ người dùng.")

    add_figure(doc, IMG_PM_T1, "Hình 2.7. Minh chứng giám sát Process Monitor (EXCEL.EXE) trong ca T1 — truy cập khóa Security và thư viện VBE7 bị chặn thực thi")
    add_p(doc, "Để cung cấp bằng chứng cấp hệ điều hành ngoài giao diện đồ họa, Hình 2.7 và Bảng 2.4 đối chiếu số liệu trích xuất từ hai tệp nhật ký Process Monitor thực tế (T0_procmon_excel.csv và T1_procmon_excel.csv).")

    pm_rows = [
        ("Thời điểm hoàn tất thu mẫu (UTC+7)", "2026-12-19 18:36:45 +07:00", "2026-12-19 18:37:51 +07:00"),
        ("Tổng sự kiện toàn hệ thống", "304.053 sự kiện", "238.760 sự kiện"),
        ("Tổng sự kiện của tiến trình EXCEL.EXE", "62.992 sự kiện", "62.161 sự kiện"),
        ("Sự kiện lọc (Tệp mẫu / Security / VBE)", "785 sự kiện", "1.029 sự kiện"),
        ("Thao tác tệp tới thư mục mẫu", "114 sự kiện", "144 sự kiện"),
        ("Đọc khóa Registry Security (Trust Center)", "505 lượt", "551 lượt"),
        ("Tham chiếu thư viện VBE7 (VBA Engine)", "0 lượt (không có VBA)", "68 lượt (kiểm tra cấu trúc, bị chặn chạy)"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 2.4. Đối chiếu nhật ký Sysinternals Process Monitor (EXCEL.EXE) giữa ca T0 và ca T1 [OBS-ACTUAL]",
        ["Chỉ số đo lường từ CSV thực tế", "Ca T0 (macro-control.xlsx)", "Ca T1 (macro-demo.xlsm)"],
        pm_rows,
        col_widths_cm=[6.1, 4.7, 4.7],
        font_size=10.5
    )
    add_p(doc, "Số liệu từ Bảng 2.4 khẳng định điểm khác biệt cốt lõi ở cấp nhân: trong cả T0 và T1, Excel đều đọc khóa cấu hình Security (505 và 551 lượt), nhưng chỉ ở T1 mới xuất hiện 68 tham chiếu liên quan VBE7 khi phân tích tệp .xlsm, đồng thời không ghi nhận tiến trình con độc hại hay ghi dữ liệu ra ô B2 do cơ chế chặn mặc định đã ngăn thực thi.")

    # 2.4
    add_h2(doc, "2.4. Mô phỏng kiểm chứng phòng vệ nền tảng (U1) và bảo vệ dữ liệu Word (K1)")
    add_h3(doc, "2.4.1. Mục tiêu và kết quả thực tế ca U1 [OBS-ACTUAL]")
    add_p(doc, "Ca U1 nhằm xác minh lớp phòng vệ nền tảng của máy ảo sạch trước khi tiếp xúc với bất kỳ mẫu thử nào. Kết quả thu thập trực tiếp lúc 00:03–00:05 UTC+7 ngày 08/12/2026 cho thấy dịch vụ Microsoft Defender hoạt động đầy đủ (AMServiceEnabled = True, AntivirusEnabled = True, RealTimeProtectionEnabled = True). Đáng chú ý, cơ sở dữ liệu nhận diện ban đầu của VM ở mức cũ (1.303.25.0 ngày 24/09/2019) và đã được cập nhật thành công qua Update-MpSignature lên phiên bản 1.463.651.0 (cập nhật 07/12/2026 15:01:41), Engine 1.1.26100.4. Năm bản vá Windows gần nhất gồm KB5014032, KB5025315, KB5026361, KB5022502 và KB5015684. Hình 2.8 ghi nhận song song giao diện Windows Security và bảng thông số hệ thống thực tế.")

    add_figure(doc, IMG_U1, "Hình 2.8. Minh chứng ca U1 — Trạng thái Microsoft Defender (1.463.651.0), Windows 10 Pro 22H2 và Office 16.0.20326.20318")
    add_p(doc, "Hình 2.8 là bằng chứng xác thực [OBS-ACTUAL] cho thấy máy ảo đã cập nhật chữ ký bảo vệ thời gian thực trước khi cô lập, đồng thời đóng vai trò mốc chuẩn để tạo snapshot sạch trước các lượt chạy mẫu.")

    add_h3(doc, "2.4.2. Kiểm chứng cấu trúc mã hóa và mở tài liệu Word ca K1 [OBS-ACTUAL]")
    add_p(doc, "Đối với ca K1, nhóm tạo tài liệu giả lập tai-lieu-gia-lap-k1.docx bằng Microsoft Word desktop với bảng dữ liệu hư cấu và bật bảo vệ mật khẩu qua cơ chế Encrypt with Password. Kiểm tra nhị phân đầu tệp xác nhận chữ ký định dạng D0-CF-11-E0 (container mã hóa OLE2 thay cho cấu trúc ZIP văn bản thuần 50-4B-03-04). Trong phiên RUN_20261219_02 trên máy ảo cô lập, nhóm thực hiện đầy đủ hai lượt kiểm chứng giao diện Word (mật khẩu thử nghiệm được nhập trực tiếp và không ghi lại trong bất kỳ ảnh chụp hay tài liệu nào): lượt K1-A nhập sai mật khẩu bị Word từ chối mở tệp (Hình 2.9), lượt K1-B nhập đúng mật khẩu giải mã hiển thị chính xác bảng dữ liệu giả lập HS-SIM-001 đến HS-SIM-003 (Hình 2.10).")

    add_figure(doc, IMG_K1A, "Hình 2.9. Minh chứng ca K1 (lượt nhập sai mật khẩu) — Word từ chối truy cập với thông báo The password is incorrect")
    add_p(doc, "Hình 2.9 xác nhận cơ chế bảo vệ ở mức tệp từ chối giải mã và không làm lộ bất kỳ thành phần văn bản nào khi người dùng không cung cấp đúng bí mật xác thực.")

    add_figure(doc, IMG_K1B, "Hình 2.10. Minh chứng ca K1 (lượt nhập đúng mật khẩu) — Giải mã thành công bảng dữ liệu giả lập trên VM cô lập")
    add_p(doc, "Hình 2.10 cho thấy dữ liệu nhạy cảm giả lập (NHAN DU LIEU GIA LAP - CA KIEM THU MA HOA K1) chỉ được khôi phục nguyên vẹn sau khi xác thực thành công.")

    add_h3(doc, "2.4.3. Tổng hợp trạng thái toàn bộ các ca thực nghiệm Chương 2")
    sum2_rows = [
        ("E1", "Trình duyệt ngoại tuyến", "Đạt kiểm tra trình duyệt (0 yêu cầu mạng ngoài; ảnh E1-demo.png)", "Đạt [OBS-ACTUAL]"),
        ("S1", "Trình duyệt ngoại tuyến", "Đạt kiểm tra trình duyệt (0 yêu cầu mạng ngoài; ảnh S1-demo.png)", "Đạt [OBS-ACTUAL]"),
        ("U1", "VM Windows 10 x64 (chuẩn bị)", "Defender 1.463.651.0 Real-Time ON; Win 10 19045.2965; Office 20318", "Đạt [OBS-ACTUAL]"),
        ("ISO", "VM Windows 10 x64 (cô lập)", "Ethernet0=Disabled/Not Present; SharedFolders disabled; SNAP_ISOLATED_CLEAN", "Đạt [OBS-ACTUAL]"),
        ("T0", "VM Windows 10 x64 (cô lập)", "macro-control.xlsx mở bình thường, B2 trống; Procmon 0 tham chiếu VBE7", "Đạt [OBS-ACTUAL]"),
        ("T1", "VM Windows 10 x64 (cô lập)", "macro-demo.xlsm bị cảnh báo vàng chặn, B2 trống; Procmon 1.029 sự kiện lọc", "Đạt [OBS-ACTUAL]"),
        ("T2", "VM Windows 10 x64 (chữ ký số)", "Dừng thử ký theo handoff; giữ VBAWarnings=2, không cấp Trusted Publishers", "Chưa thực nghiệm — thiếu chữ ký VBA được phê duyệt"),
        ("K1", "VM Windows 10 x64 (cô lập)", "OLE2 D0-CF-11-E0; sai mật khẩu bị từ chối (K1-A), đúng mật khẩu giải mã (K1-B)", "Đạt [OBS-ACTUAL]"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 2.5. Tổng hợp trạng thái thực nghiệm các ca E1, S1, U1, ISO, T0–T2 và K1",
        ["Mã ca", "Môi trường áp dụng", "Tóm tắt kết quả / Điều kiện hiện tại", "Trạng thái"],
        sum2_rows,
        col_widths_cm=[1.5, 3.8, 6.2, 4.0],
        font_size=10.5
    )

    # ==================== CHƯƠNG 3 ====================
    add_chapter(doc, 3, "PHƯƠNG ÁN XỬ LÝ VÀ KHẮC PHỤC SỰ CỐ")
    add_p(doc, "Chương 3 xây dựng hệ thống phương án phát hiện, khoanh vùng, khắc phục và phòng ngừa sự cố bảo đảm tính đối xứng 1–1 với ba nhóm kịch bản mô phỏng ở Chương 2 (Mục 3.2 đối xứng 2.2; Mục 3.3 đối xứng 2.3; Mục 3.4 đối xứng 2.4), đặt trên nền tảng khung quy trình ứng phó sự cố quốc tế NIST SP 800-61 Rev. 3 [12].")

    # 3.1
    add_h2(doc, "3.1. Quy trình chuẩn tiếp nhận và ứng phó sự cố an toàn thông tin")
    add_h3(doc, "3.1.1. Khung quy trình 4 bước theo NIST SP 800-61 Rev. 3")
    add_p(doc, "Theo khuyến nghị NIST SP 800-61 Rev. 3 [12], công tác ứng phó sự cố mã độc macro được tổ chức thành bốn giai đoạn liên hoàn gồm Chuẩn bị, Phát hiện và Phân tích, Ngăn chặn – Loại bỏ – Khôi phục, và Rút kinh nghiệm phòng ngừa tái diễn. Đặc biệt tại bước Phân tích, quy trình thiết lập cơ chế phân luồng hai nhánh dựa trên bằng chứng thực chất nhằm tránh xử lý quá mức với trường hợp chỉ bị cảnh báo chặn nhưng không bỏ sót trường hợp người dùng đã bấm kích hoạt nội dung động, như minh họa tại Hình 3.1.")

    add_figure(doc, IMG_3_1, "Hình 3.1. Quy trình ứng phó sự cố mã độc Macro 4 bước theo NIST SP 800-61 Rev. 3 và sơ đồ phân luồng")
    add_p(doc, "Hình 3.1 cho thấy sự gắn kết trực tiếp với kết quả Chương 2: mọi biện pháp phòng vệ cài đặt sẵn ở bước Chuẩn bị (như khóa VBAWarnings = 2 và cập nhật Defender ở ca U1) quyết định khả năng chặn đứng mối đe dọa tại Luồng 1, trong khi snapshot sạch SNAP_BASELINE_PRE_RUN là điểm tựa để thực thi Luồng 2 nhanh chóng và an toàn.")

    add_h3(doc, "3.1.2. Phân công vai trò, mốc thời gian và tiêu chí đóng sự cố")
    sla_rows = [
        ("Tiếp nhận & Phân luồng", "Đầu mối tiếp nhận / Sinh viên trực", "<= 15 phút", "Mã sự cố, giờ UTC+7, kết luận Luồng 1 hay Luồng 2"),
        ("Ngăn chặn & Bảo toàn chứng cứ", "Đinh Gia Bảo (dtc245220019)", "<= 30 phút (Luồng 2: ngắt mạng ngay)", "Ảnh hiện trạng, SHA-256 tệp mẫu, log Defender/Procmon"),
        ("Loại bỏ & Khôi phục VM", "Đinh Gia Bảo & Trần Đặng Công Tâm", "<= 2 giờ trên môi trường lab", "Ảnh xác minh khôi phục từ SNAP_BASELINE_PRE_RUN"),
        ("Rà soát & Đóng sự cố", "Trần Đặng Công Tâm (dtc245220005)", "Trong ngày làm việc", "Biên bản đóng sự cố và cập nhật ma trận kiểm soát"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 3.1. Phân công trách nhiệm, mốc thời gian mục tiêu và đầu ra xác minh theo giai đoạn",
        ["Giai đoạn ứng phó", "Người phụ trách", "Mốc thời gian mục tiêu", "Đầu ra xác minh bắt buộc"],
        sla_rows,
        col_widths_cm=[3.5, 3.8, 3.5, 4.7],
        font_size=10.5
    )
    add_p(doc, "Một sự cố chỉ được phép đóng khi thỏa mãn đủ bốn tiêu chí: tệp nghi vấn đã được cách ly và ghi nhận mã băm SHA-256; máy trạm nghi nhiễm đã được xác minh sạch hoặc khôi phục từ snapshot chuẩn; cấu hình VBAWarnings, Microsoft Defender và bản vá được kiểm tra đạt chuẩn; và nguyên nhân gốc rễ đã được cập nhật vào tài liệu phòng ngừa.")

    # 3.2
    add_h2(doc, "3.2. Phương án xử lý sự cố tiếp nhận tài liệu Macro qua Email và Mạng xã hội")
    add_h3(doc, "3.2.1. Phát hiện và khoanh vùng sự cố trên hai kênh tiếp nhận")
    add_p(doc, "Đối với sự cố phát sinh từ kênh Thư điện tử (đối xứng E1), người phụ trách kiểm tra các dấu hiệu gồm tệp đính kèm .xlsm/.docm ngoài quy trình, miền gửi bất thường hoặc nội dung tạo áp lực khẩn cấp [4]. Thao tác khoanh vùng yêu cầu giữ nguyên trạng thái chưa mở tệp, trích xuất siêu dữ liệu thư (người gửi, tiêu đề, thời gian nhận) và truy vết các hộp thư nội bộ khác cùng nhận tệp để ngăn chuyển tiếp dây chuyền.")
    add_p(doc, "Đối với sự cố phát sinh từ kênh Mạng xã hội (đối xứng S1), dấu hiệu nhận diện là liên kết rút gọn hoặc tệp chia sẻ từ tài khoản quen nhưng ngữ cảnh hội thoại bất thường [5]. Thao tác khoanh vùng gồm ngừng mở liên kết/tệp, liên hệ xác minh trực tiếp qua điện thoại với chủ tài khoản để kiểm tra nguy cơ tài khoản bị chiếm quyền, đồng thời rà soát danh sách thành viên nhóm đã tiếp cận đường dẫn [5].")
    add_h3(doc, "3.2.2. Loại bỏ nguyên nhân và khôi phục trạng thái an toàn")
    add_p(doc, "Ở mức hạ tầng thư điện tử, quản trị viên thực hiện thu hồi và cách ly thư khỏi các hộp thư liên quan, đồng thời bổ sung quy tắc chặn miền hoặc địa chỉ phát tán tại cổng lọc thư [4]. Ở mức nền tảng mạng xã hội, người dùng và quản trị nhóm sử dụng công cụ báo cáo vi phạm của nền tảng, thu hồi tệp chia sẻ và phát cảnh báo ngay tới các thành viên [5]. Nếu tệp đã lỡ tải xuống đĩa cứng (nhưng chưa mở), tiến hành băm SHA-256 để lưu dấu vết rồi xóa hoặc chuyển vào vùng cách ly.")
    add_h3(doc, "3.2.3. Biện pháp phòng ngừa và kiểm chứng kết quả")
    add_p(doc, "Biện pháp phòng ngừa dài hạn là áp đặt chính sách chặn hoặc cách ly tệp đính kèm chứa macro từ người gửi bên ngoài ngay tại cổng thư, kết hợp duy trì cơ chế gắn nhãn Mark of the Web của hệ điều hành [1], [4]. Ở lớp nhận thức, người dùng tuân thủ quy tắc ba bước từ mô phỏng E1/S1: Không mở ngay – Xác minh ngoài kênh – Báo cáo đầu mối ATTT. Trong phiên kiểm thử tiếp theo, nhóm sẽ kết hợp E1/S1 với ca T1 để chụp ảnh kiểm chứng rằng tệp từ hai kênh đều bị Trust Center chặn tại máy trạm.")

    # 3.3
    add_h2(doc, "3.3. Phương án xử lý sự cố phát hiện hoặc nghi ngờ thực thi Macro VBA trên máy trạm")
    add_h3(doc, "3.3.1. Phát hiện và khoanh vùng theo hai luồng mức độ")
    add_p(doc, "Khi nhận báo cáo đã mở tệp Office chứa macro (đối xứng mục 2.3), đội ứng phó phân tách rõ hai trường hợp: Tại Luồng 1 (chỉ xuất hiện thanh cảnh báo chặn như kỳ vọng của ca T1 và người dùng chưa bấm Enable Content), hệ thống được xác nhận chưa thực thi mã VBA; thao tác xử lý là đóng tệp, chụp ảnh cảnh báo, lấy SHA-256 và quét nhanh bằng Microsoft Defender. Tại Luồng 2 (nghi ngờ người dùng đã bấm kích hoạt nội dung hoặc có dấu hiệu thay đổi dữ liệu/tiến trình con bất thường), cần ngắt kết nối mạng máy trạm ngay lập tức (ngắt Network Adapter, tắt Shared Folders, Clipboard, Drag & Drop trên VMware) để cô lập hoàn toàn phạm vi ảnh hưởng [12].")
    add_h3(doc, "3.3.2. Loại bỏ tác nhân và kết quả diễn tập khôi phục máy ảo (M3.1) [OBS-ACTUAL]")
    add_p(doc, "Trước khi làm sạch máy trạm ở Luồng 2, đội ứng phó bảo toàn bộ chứng cứ gồm ảnh chụp hiện trạng, tệp mẫu nghi vấn và nhật ký Microsoft Defender hoặc Process Monitor (EXCEL.EXE). Trong phiên RUN_20261219_02 lúc 18:40–18:43 UTC+7 ngày 19/12/2026, nhóm đã thực hiện diễn tập khôi phục thực tế (M3.1): tạo trạng thái giả định nghi nhiễm tại thư mục tạm trên máy ảo (Hình 3.2), sau đó hoàn nguyên VMware về snapshot sạch SNAP_ISOLATED_CLEAN và chạy kiểm tra xác minh hậu khôi phục (Hình 3.3, nhật ký M3_recovery_verify.txt).")

    add_figure(doc, IMG_M3A, "Hình 3.2. Diễn tập M3.1 (trước khôi phục) — Hiện trạng máy ảo cô lập có thư mục mẫu nghi vấn trước khi hoàn nguyên")
    add_p(doc, "Hình 3.2 ghi nhận trạng thái trước khôi phục làm mốc đối chứng nhằm chứng minh thao tác hoàn nguyên snapshot sẽ xóa sạch hoàn toàn dấu vết phát sinh trong phiên thử nghiệm.")

    add_figure(doc, IMG_M3B, "Hình 3.3. Diễn tập M3.1 (hậu khôi phục) — Xác minh thư mục nghi vấn đã xóa, Ethernet0=Not Present, Defender ON, VBAWarnings=2")
    add_p(doc, "Kết quả xác minh tại Hình 3.3 và Bảng 3.2 khẳng định máy ảo đã trở về trạng thái sạch ban đầu: thư mục nghi vấn không còn tồn tại (False), card mạng vẫn ở trạng thái cô lập (Ethernet0 = Not Present), Microsoft Defender Real-Time đang bật (1.463.651.0), và chính sách bảo vệ VBAWarnings = 2, AccessVBOM = 0 được bảo toàn nguyên vẹn.")

    drill_rows = [
        ("1. Ghi nhận hiện trạng nghi vấn & cô lập VM", "18:40 +07:00 (19/12)", "Đinh Gia Bảo", "EV_M3_07A_PRE_RECOVERY.png", "Hoàn tất [OBS-ACTUAL]"),
        ("2. Hoàn nguyên VM về SNAP_ISOLATED_CLEAN", "18:41 +07:00 (19/12)", "Đinh Gia Bảo", "vmrun revertToSnapshot SNAP_ISOLATED_CLEAN", "Hoàn tất [OBS-ACTUAL]"),
        ("3. Xác minh hậu khôi phục (Defender, VBAWarnings)", "18:43 +07:00 (19/12)", "Trần Đặng Công Tâm", "EV_M3_07B_POST_RECOVERY_VERIFIED.png & M3_recovery_verify.txt", "Hoàn tất [OBS-ACTUAL]"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 3.2. Kết quả diễn tập khôi phục máy ảo từ snapshot sạch SNAP_ISOLATED_CLEAN (M3.1)",
        ["Bước diễn tập", "Thời điểm (UTC+7)", "Người thực hiện", "Bằng chứng đã thu", "Trạng thái"],
        drill_rows,
        col_widths_cm=[4.2, 2.5, 2.8, 3.2, 2.8],
        font_size=10.5
    )

    add_h3(doc, "3.3.3. Biện pháp phòng ngừa và kiểm chứng gia cố chính sách VBA")
    add_p(doc, "Về mặt gia cố dài hạn, tổ chức giữ nguyên trạng thái chặn macro nguồn Internet, tuyệt đối không bật tùy chọn cho phép mọi macro [1]. Với các biểu mẫu nghiệp vụ cần tự động hóa, chỉ áp dụng chính sách cho phép macro đã ký số bởi chứng thư nội bộ nằm trong danh mục Trusted Publishers được quản trị tập trung qua Group Policy, đồng thời bật quy tắc Attack Surface Reduction (ASR) để ngăn ứng dụng Office khởi chạy tiến trình con trái phép [1], [6].")

    # 3.4
    add_h2(doc, "3.4. Phương án xử lý sự cố thiếu cập nhật nền tảng và bảo vệ chống phơi nhiễm dữ liệu")
    add_h3(doc, "3.4.1. Phát hiện và khoanh vùng lỗ hổng nền tảng, nguy cơ phơi nhiễm")
    add_p(doc, "Đối xứng với mục 2.4 (ca U1 và K1), kết quả thực tế từ ca U1 cho thấy trước khi cập nhật, máy ảo Windows 10 dùng bộ định nghĩa Microsoft Defender cũ từ năm 2019 (1.303.25.0) và bản vá Windows từ năm 2023. Nếu vận hành thực tế ở trạng thái này, máy trạm dễ bỏ sót mẫu mã độc mới hoặc tồn tại lỗ hổng phân tích cú pháp Office. Song song đó, các tài liệu chứa dữ liệu nhạy cảm nếu không được mã hóa ở cấp tệp và cấp thiết bị sẽ đối mặt nguy cơ lộ lọt khi tài khoản hoặc ổ cứng bị truy cập trái phép [9], [10].")
    add_h3(doc, "3.4.2. Khắc phục nền tảng và phân tầng bảo vệ dữ liệu")
    add_p(doc, "Biện pháp khắc phục trực tiếp là duy trì cập nhật chữ ký Defender (đã kiểm chứng nâng lên 1.463.651.0 trong U1), thiết lập lịch cập nhật định kỳ cho Windows Update và kênh Office [6], [7], [8]. Đối với bảo vệ tính bí mật và toàn vẹn dữ liệu, tổ chức cần triển khai phối hợp bốn lớp bổ trợ nhau như tổng hợp tại Bảng 3.3, lưu ý không đánh đồng mã hóa đường truyền hay mã hóa tệp với cơ chế chặn thực thi macro của Office.")

    enc_rows = [
        ("Mã hóa tệp Word (Ca K1)", "Dữ liệu trong từng tệp tài liệu", "Ngăn đọc trái phép khi gửi nhầm hoặc rò rỉ tệp [9]", "Dùng mật khẩu mạnh, lưu tách biệt khỏi tệp"),
        ("BitLocker toàn ổ đĩa", "Dữ liệu lưu trữ trên thiết bị (at rest)", "Bảo vệ dữ liệu khi thất lạc, mất cắp máy tính [10]", "Kết hợp TPM và sao lưu khóa khôi phục an toàn"),
        ("Giao thức HTTPS / TLS", "Dữ liệu trên đường truyền (in transit)", "Chống nghe lén, sửa đổi gói tin qua mạng [11]", "Không thay thế việc kiểm tra mã độc trong tệp"),
        ("Hàm băm SHA-256", "Tính toàn vẹn tệp tin", "Phát hiện sai lệch tệp mẫu trước và sau truyền/lưu", "Đối chiếu qua PowerShell Get-FileHash"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 3.3. Phân tầng vai trò các lớp bảo vệ dữ liệu và kiểm soát toàn vẹn",
        ["Cơ chế bảo vệ", "Phạm vi bảo vệ", "Mục tiêu an toàn thông tin", "Lưu ý triển khai"],
        enc_rows,
        col_widths_cm=[3.2, 3.5, 4.5, 4.3],
        font_size=10.5
    )

    add_h3(doc, "3.4.3. Ma trận biện pháp phòng tránh – phát hiện – khắc phục tổng hợp")
    mat_rows = [
        ("Phòng tránh", "Chặn macro nguồn Internet và macro chưa ký", "Trust Center (VBAWarnings=2, MotW)", "Đinh Gia Bảo", "Đã giữ nguyên VBAWarnings=2"),
        ("Phòng tránh", "Chỉ duyệt macro có chữ ký tin cậy", "Trusted Publishers & Group Policy", "Quản trị ATTT", "Nêu rõ điều kiện ở ca T2"),
        ("Phòng tránh", "Xác minh nguồn tài liệu Email & MXH", "Người dùng cuối (kịch bản E1, S1)", "Trần Đặng Công Tâm", "Đã minh họa ngoại tuyến E1/S1"),
        ("Phòng tránh", "Bảo vệ tính bí mật tài liệu nhạy cảm", "Encrypt with Password (K1), BitLocker, TLS", "Trần Đặng Công Tâm", "Đạt K1-A & K1-B (OLE2 D0-CF-11-E0)"),
        ("Phát hiện", "Nhận diện tệp nghi vấn khi ghi đĩa", "Defender Real-Time & chữ ký mới (U1)", "Đinh Gia Bảo", "Đạt U1: Defender 1.463.651.0"),
        ("Phát hiện", "Giám sát hành vi tiến trình Office", "Process Monitor (EXCEL.EXE), Event Log", "Trần Đặng Công Tâm", "Đạt T0 (0 VBE7) & T1 (1.029 lọc)"),
        ("Khắc phục", "Cô lập máy trạm & bảo toàn chứng cứ", "Ngắt mạng VM, thu mẫu + SHA-256", "Bảo & Tâm", "Đạt ISO (Ethernet0=Disabled)"),
        ("Khắc phục", "Khôi phục trạng thái sạch đã xác minh", "Snapshot SNAP_ISOLATED_CLEAN", "Đinh Gia Bảo", "Đạt M3.1 (18:43 +07:00, 19/12)"),
    ]
    add_table_with_caption(
        doc,
        "Bảng 3.4. Ma trận giải pháp phòng tránh, phát hiện và khắc phục sự cố mã độc Macro",
        ["Nhóm", "Mục tiêu kiểm soát", "Công cụ / Lớp áp dụng", "Người phụ trách", "Bằng chứng / Trạng thái"],
        mat_rows,
        col_widths_cm=[2.2, 3.6, 3.7, 2.6, 3.4],
        font_size=10.0
    )

    # ==================== KẾT LUẬN ====================
    add_unnumbered_h1(doc, "KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", page_break=True)
    add_p(doc, "Qua quá trình nghiên cứu và triển khai theo cấu trúc ba chương gắn với 10 tiêu chí đánh giá của học phần Kiểm thử xâm nhập mạng, đề tài đã hoàn thành các nội dung cốt lõi sau:", bold_prefix="Kết luận chung: ")
    add_bullet(doc, "Về mặt lý thuyết (Chương 1 – Tiêu chí 1 đến 4): ", "Đã hệ thống hóa bản chất, đặc điểm, bối cảnh lịch sử từ WM/Concept (1995) đến Melissa (1999), phân tích tác động theo tam giác CIA và so sánh toàn diện hai kênh phát tán thư điện tử và mạng xã hội cùng điểm hội tụ tại Microsoft Office Trust Center.")
    add_bullet(doc, "Về mặt môi trường và thực nghiệm (Chương 2 – Tiêu chí 5 đến 7): ", "Đã hoàn tất mô phỏng ngoại tuyến E1/S1 (0 yêu cầu mạng ngoài), hoàn thành ca U1 trên máy ảo Windows 10 Pro 22H2 (Defender 1.463.651.0), hoàn tất cô lập VMware (Ethernet0=Disabled, SharedFolders disabled, SNAP_ISOLATED_CLEAN), và thực nghiệm thành công T0, T1 (kèm nhật ký Process Monitor EXCEL.EXE đối chiếu 0 so với 68 tham chiếu VBE7) và K1 (nhập sai từ chối / nhập đúng giải mã) với toàn bộ tệp mẫu, ảnh chụp và log được niêm phong SHA-256.")
    add_bullet(doc, "Về mặt ứng phó sự cố (Chương 3 – Tiêu chí 8 đến 10): ", "Đã thiết kế quy trình ứng phó bốn bước theo NIST SP 800-61 Rev. 3 đối xứng 1–1 với Chương 2, đồng thời hoàn tất diễn tập khôi phục máy ảo M3.1 về SNAP_ISOLATED_CLEAN lúc 18:40–18:43 +07:00 ngày 19/12/2026 với xác minh hậu khôi phục đầy đủ.")
    add_p(doc, "Giới hạn hiện tại của báo cáo là ca T2 giữ nguyên trạng thái Chưa thực nghiệm — thiếu chữ ký VBA được phê duyệt nhằm bảo toàn chính sách bảo vệ mặc định của Windows/Office (VBAWarnings = 2, AccessVBOM = 0) và không cấp chứng thư tin cậy tự phát hành. Phần còn lại trước khi nộp là nhóm tự quay video tổng hợp trình bày 6–8 phút dựa trên các ảnh chụp, nhật ký đã niêm phong và cập nhật mục lục tự động (Ctrl+A rồi F9) trong Microsoft Word trước khi xuất bản PDF nộp bài.", bold_prefix="Hạn chế và hướng phát triển: ")

    # ==================== TÀI LIỆU THAM KHẢO ====================
    add_unnumbered_h1(doc, "TÀI LIỆU THAM KHẢO", page_break=True)
    refs = [
        "[1] Microsoft Learn. Macros from the internet are blocked by default in Office. Tài liệu kỹ thuật Microsoft 365 Apps Security.",
        "[2] Microsoft. Security Intelligence Report, volume 7, tháng 1 đến tháng 6 năm 2009, trang 19 (WM/Concept).",
        "[3] Federal Bureau of Investigation (FBI). Melissa Virus — Hồ sơ lịch sử an ninh mạng.",
        "[4] Federal Trade Commission (FTC). How To Recognize and Avoid Phishing Scams.",
        "[5] Federal Trade Commission (FTC). How are scammers trying to reach you? (Consumer Alerts, 2026).",
        "[6] Microsoft Learn. Microsoft Defender Antivirus in Windows.",
        "[7] Microsoft Support. Windows Update FAQ.",
        "[8] Microsoft Support. How to update Microsoft 365 or Office for Windows.",
        "[9] Microsoft Support. Protect a Word document with a password.",
        "[10] Microsoft Learn. BitLocker device encryption overview.",
        "[11] NIST. Guidelines for the Selection, Configuration, and Use of TLS Implementations, SP 800-52 Rev. 2.",
        "[12] NIST. Incident Response Recommendations and Considerations for Cybersecurity Risk Management, SP 800-61 Rev. 3.",
        "[13] Microsoft Support. Change macro security settings in Excel.",
    ]
    for rtxt in refs:
        p = add_p(doc, rtxt, indent=False)
        p.paragraph_format.left_indent = Cm(0.8)
        p.paragraph_format.first_line_indent = Cm(-0.8)
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(3)

    # ==================== PHỤ LỤC ====================
    add_unnumbered_h1(doc, "PHỤ LỤC. BIÊN BẢN MINH CHỨNG VÀ NIÊM PHONG SHA-256", page_break=True)
    add_h2(doc, "Phụ lục A. Thông tin lượt thực nghiệm và nhật ký diễn giải")
    app_info = [
        ("Mã phiên và thời điểm (UTC+7)", "RUN_20261208_01 (chuẩn bị) · RUN_20261219_02 (2026-12-19 18:30–18:47 +07:00)"),
        ("Người thao tác và người ghi", "Đinh Gia Bảo (dtc245220019), Trần Đặng Công Tâm (dtc245220005)"),
        ("VM, hypervisor, snapshot sạch", "VMware Workstation · Windows 10 x64 · Snapshot: SNAP_ISOLATED_CLEAN"),
        ("Trạng thái mạng & cô lập", "Ethernet0 = Disabled / Not Present, SharedFolders disabled trước T0/T1/K1"),
        ("Hệ điều hành & Office thực tế", "Windows 10 Pro 22H2 (19045.2965) · Office 16.0.20326.20318 (O365HomePremRetail, x86)"),
        ("Chính sách VBA giữ nguyên", "VBAWarnings = 2 (Disable VBA macros with notification), AccessVBOM = 0"),
    ]
    add_table_with_caption(
        doc,
        "Bảng A.1. Thông tin các phiên thực nghiệm RUN_20261208_01 và RUN_20261219_02",
        ["Trường thông tin", "Giá trị đã xác minh thực tế"],
        app_info,
        col_widths_cm=[5.2, 10.3],
        font_size=10.5
    )

    log_rows = [
        ("E1, S1 / Lượt 1", "2026-12-07 21:00 +07:00", "Chrome ngoại tuyến (390/768/1440 px), 0 yêu cầu mạng ngoài", "Hai nhánh mô phỏng đạt kiểm tra trình duyệt"),
        ("U1 / RUN_20261208_01", "2026-12-08 00:00–00:05 +07:00", "Cập nhật Defender 1.463.651.0, kiểm tra 5 KB Windows & Office", "Đạt [OBS-ACTUAL]; ghi nhận [DEV] chạy trên Win 10 Pro 22H2"),
        ("T2 (dừng theo handoff)", "2026-12-08 00:14–00:36 +07:00", "PowerShell không hỗ trợ SIP .xlsm; VBA Editor chưa ghi DigitalSignature", "Chưa thực nghiệm — thiếu chữ ký VBA được phê duyệt"),
        ("ISO / RUN_20261219_02", "2026-12-19 18:34 +07:00", "Ngắt Ethernet0, tắt SharedFolders, lưu SNAP_ISOLATED_CLEAN", "Đạt [OBS-ACTUAL] — VM cô lập hoàn toàn"),
        ("T0 & T1 + Procmon", "2026-12-19 18:36–18:38 +07:00", "T0 mở sạch (0 VBE7); T1 bị thanh cảnh báo chặn (1.029 lọc, 68 VBE7)", "Đạt [OBS-ACTUAL] — ô KIEMTHU!B2 trống ở cả T0 và T1"),
        ("K1-A & K1-B", "2026-12-19 18:39 +07:00", "Word từ chối sai mật khẩu (K1-A); giải mã dữ liệu giả khi đúng (K1-B)", "Đạt [OBS-ACTUAL] — không rò rỉ mật khẩu"),
        ("M3.1 / Khôi phục VM", "2026-12-19 18:40–18:43 +07:00", "Hoàn nguyên về SNAP_ISOLATED_CLEAN, xác minh xóa thư mục nghi vấn", "Đạt [OBS-ACTUAL] — Defender ON, VBAWarnings=2"),
    ]
    add_table_with_caption(
        doc,
        "Bảng A.2. Nhật ký diễn giải các mốc thực nghiệm đã ghi nhận",
        ["Mã ca/lượt", "Mốc giờ (UTC+7)", "Quan sát và điều kiện", "Kết luận / Hướng xử lý tiếp"],
        log_rows,
        col_widths_cm=[2.8, 3.0, 5.2, 4.5],
        font_size=10.0
    )

    sha_rows = [
        ("lab/mau/macro-control.xlsx", "Mẫu đối chứng T0", "0BF8571C02CA110CBF024D9AEF0D22C0C69BF9BF317B9C32DD1EF290A0F579C5"),
        ("lab/mau/macro-demo.xlsm", "Mẫu macro lành tính T1/T2", "A36DA8F363366F4C8820B0A9EECC717C2619573C646E4ED6BA5BDF1F971D8132"),
        ("lab/mau/tai-lieu-gia-lap-k1.docx", "Mẫu Word mã hóa K1", "20A8919E7A1DCDD59B77298C9631C5B9646894CEB9CA45306E6A1AAE6BDC934F"),
        ("lab/minh-chung/EV_U1_01_DEFENDER_PATCH_STATUS.png", "Ảnh minh chứng U1", "AC51A36F0FB2D05F5BA1E97C4881167339A3E3FF6D65B8DF827A843F0830CF5A"),
        ("lab/minh-chung/EV_ISO_02_VM_ISOLATED_POLICY.png", "Ảnh cô lập VM & chính sách", "2A4D58BCED8D27F0DF6A553A7206E88D2007F65D5ADA47075FA934B2A6BB5239"),
        ("lab/minh-chung/EV_T0_03_XLSX_CONTROL_EMPTY_B2.png", "Ảnh ca đối chứng T0", "CA8AF4357E7E85F74082F1BA6824519D65041B9BA91E4DEC3064BADA63C519F9"),
        ("lab/minh-chung/EV_T1_04_POLICY_BLOCKED_EMPTY_B2.png", "Ảnh ca chặn macro T1", "C24A7D7FEECC0555C3D0DBAD947961C5EBA04CF2FB3894D5A2899C97C788E23B"),
        ("lab/minh-chung/EV_PROCMON_T1_EXCEL_TRACE.png", "Ảnh Procmon T1 EXCEL.EXE", "ABE1434698928C0490F6C3DB15BEE35D0955A077E332DF5AB8778C3CEA651A21"),
        ("lab/minh-chung/EV_K1_06A_WRONG_PASSWORD_DENIED.png", "Ảnh K1 sai mật khẩu", "7A4C626E7392E446949FF5A1BACAB6E1E7472C68BF45A499337224EFE55B52A0"),
        ("lab/minh-chung/EV_K1_06B_CORRECT_PASSWORD_DECRYPTED.png", "Ảnh K1 đúng mật khẩu", "251953B28B91DB0732127D93031812358F2686E0FD297711AB521968190B242C"),
        ("lab/minh-chung/EV_M3_07A_PRE_RECOVERY.png", "Ảnh M3.1 trước khôi phục", "30D142E3D182DB9D416F980383FC105F44B69DD5905100AB00626158E212CE75"),
        ("lab/minh-chung/EV_M3_07B_POST_RECOVERY_VERIFIED.png", "Ảnh M3.1 sau khôi phục", "BA60ADEF62A4580D4BC6C33B35201B70F74C35016F99CA08517A9C45D24946E2"),
        ("lab/minh-chung/logs/T0_procmon_excel.csv", "Log CSV Procmon T0", "334E412D9D02FB841C05F8F9453C4153D65ED660CA9C15DCBA320193184DF1B2"),
        ("lab/minh-chung/logs/T0_procmon_summary.txt", "Tóm tắt Procmon T0", "E46A4C83170D05478354DE6F569F2A5FF1D38E7A589FB0D1BE5B336DA137A8DA"),
        ("lab/minh-chung/logs/T1_procmon_excel.csv", "Log CSV Procmon T1", "1D50B3E684B4B67D1A906F86E6CBBF6D497343AD59707A036F5340A2A334565C"),
        ("lab/minh-chung/logs/T1_procmon_summary.txt", "Tóm tắt Procmon T1", "160CE8AA6B9096062D937FE7B8A3674930C6FF43C45DE952B8E3C453185D40AE"),
        ("lab/minh-chung/logs/M3_recovery_verify.txt", "Log xác minh M3.1", "B1C3F4D2BED920C5B40D7FD2ADF99737696D5F191EA4397DFFDEB5E0A7628E04"),
        ("lab/minh-chung-demo/E1-demo.png", "Ảnh mô phỏng E1", "7BE56DD1F7E2B338F6AFA760CDFACF0FBFC5683A807A38ED5DDF2CF8E1981BCF"),
        ("lab/minh-chung-demo/S1-demo.png", "Ảnh mô phỏng S1", "2345B6FD0A31C9ED377CD16D0CDD8410CB40E6414F3400E588AE2E46FAF979DF"),
    ]
    add_table_with_caption(
        doc,
        "Bảng A.3. Danh mục niêm phong mã băm SHA-256 các tệp mẫu và minh chứng",
        ["Đường dẫn tệp", "Vai trò", "Mã băm SHA-256"],
        sha_rows,
        col_widths_cm=[5.2, 3.6, 6.7],
        font_size=9.5
    )

    doc.save(OUT_DOCX)
    print("Saved:", OUT_DOCX)

if __name__ == "__main__":
    build()
