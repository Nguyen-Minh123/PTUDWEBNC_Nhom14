# -*- coding: utf-8 -*-
"""
Script chính tạo file BAO_CAO_NHIEM_VU_NHOM_TRUONG_NGUYEN_NHAT_MINH.docx
"""

import os
import shutil
import docx
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def set_cell_shading(cell, color_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_page_number_to_footer(doc):
    for section in doc.sections:
        footer = section.footer
        p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run_prefix = p.add_run("Báo Cáo Nhiệm Vụ Nhóm Trưởng – Nguyễn Nhất Minh | Đồ Án PTUDWEBNC   |   Trang ")
        run_prefix.font.name = "Times New Roman"
        run_prefix.font.size = Pt(9.5)
        run_prefix.font.italic = True
        run_prefix.font.color.rgb = RGBColor(120, 120, 120)

        fldChar1 = OxmlElement('w:fldChar')
        fldChar1.set(qn('w:fldCharType'), 'begin')
        instrText = OxmlElement('w:instrText')
        instrText.set(qn('xml:space'), 'preserve')
        instrText.text = "PAGE"
        fldChar2 = OxmlElement('w:fldChar')
        fldChar2.set(qn('w:fldCharType'), 'separate')
        fldChar3 = OxmlElement('w:fldChar')
        fldChar3.set(qn('w:fldCharType'), 'end')

        r_page = p.add_run()
        r_page.font.name = "Times New Roman"
        r_page.font.size = Pt(9.5)
        r_page.font.bold = True
        r_page._r.append(fldChar1)
        r_page._r.append(instrText)
        r_page._r.append(fldChar2)
        r_page._r.append(fldChar3)

def create_document():
    doc = Document()
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.0)

    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Times New Roman'
    style_normal.font.size = Pt(13)
    style_normal.font.color.rgb = RGBColor(30, 30, 30)
    style_normal._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    style_normal.paragraph_format.line_spacing = 1.25
    style_normal.paragraph_format.space_after = Pt(6)

    add_page_number_to_footer(doc)
    return doc

def add_heading_1(doc, text):
    p = doc.add_heading(text, level=1)
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(15.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(180, 83, 9)
    pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="14" w:space="4" w:color="D97706"/></w:pBdr>')
    p._p.get_or_add_pPr().append(pBdr)
    return p

def add_heading_2(doc, text):
    p = doc.add_heading(text, level=2)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(30, 64, 175)
    return p

def add_heading_3(doc, text):
    p = doc.add_heading(text, level=3)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.color.rgb = RGBColor(4, 120, 87)
    return p

def add_para(doc, text, bold_prefix="", italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.25
    if bold_prefix:
        r_b = p.add_run(bold_prefix)
        r_b.font.name = 'Times New Roman'
        r_b.font.size = Pt(13)
        r_b.font.bold = True
        r_b.font.color.rgb = RGBColor(17, 24, 39)
    if text:
        r_t = p.add_run(text)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(13)
        r_t.font.italic = italic
        r_t.font.color.rgb = RGBColor(31, 41, 55)
    return p

def add_bullet(doc, bold_prefix, text):
    p = doc.add_paragraph(style='List Bullet')
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.25
    if bold_prefix:
        r_b = p.add_run(bold_prefix)
        r_b.font.name = 'Times New Roman'
        r_b.font.size = Pt(13)
        r_b.font.bold = True
        r_b.font.color.rgb = RGBColor(17, 24, 39)
    if text:
        r_t = p.add_run(text)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(13)
        r_t.font.color.rgb = RGBColor(55, 65, 81)
    return p

def add_callout_box(doc, title, items, bg_color="FEF3C7", title_color=RGBColor(146, 64, 14)):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_shading(cell, bg_color)
    set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
    
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(3)
    r_title = p.add_run(title)
    r_title.font.name = 'Times New Roman'
    r_title.font.size = Pt(12)
    r_title.font.bold = True
    r_title.font.color.rgb = title_color

    for item in items:
        p_item = cell.add_paragraph()
        p_item.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_item.paragraph_format.space_after = Pt(2)
        p_item.paragraph_format.line_spacing = 1.2
        r_bullet = p_item.add_run("• ")
        r_bullet.font.name = 'Times New Roman'
        r_bullet.font.bold = True
        r_bullet.font.color.rgb = title_color
        r_txt = p_item.add_run(item)
        r_txt.font.name = 'Times New Roman'
        r_txt.font.size = Pt(11.5)
        r_txt.font.color.rgb = RGBColor(31, 41, 55)

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(0)
    p_spacer.paragraph_format.space_after = Pt(4)

def add_code_block(doc, code_text, file_reference=""):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_shading(cell, "F3F4F6")
    set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
    
    if file_reference:
        p_file = cell.paragraphs[0]
        p_file.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_file.paragraph_format.space_after = Pt(3)
        r_file = p_file.add_run(f"📁 Vị trí mã nguồn: {file_reference}")
        r_file.font.name = 'JetBrains Mono'
        r_file.font.size = Pt(9.5)
        r_file.font.bold = True
        r_file.font.color.rgb = RGBColor(30, 64, 175)
        p_code = cell.add_paragraph()
    else:
        p_code = cell.paragraphs[0]

    p_code.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_code.paragraph_format.space_after = Pt(2)
    p_code.paragraph_format.line_spacing = 1.15
    r_code = p_code.add_run(code_text)
    r_code.font.name = 'JetBrains Mono'
    r_code.font.size = Pt(9.5)
    r_code.font.color.rgb = RGBColor(17, 24, 39)

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(0)
    p_spacer.paragraph_format.space_after = Pt(4)

def add_custom_table(doc, headers, rows):
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER

    for c_idx, h_text in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        set_cell_shading(cell, "E0E7FF") # Indigo 100
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(h_text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = RGBColor(30, 58, 138)

    for r_idx, row_data in enumerate(rows):
        row_bg = "FFFFFF" if r_idx % 2 == 0 else "F9FAFB"
        for c_idx, cell_value in enumerate(row_data):
            cell = tbl.cell(r_idx + 1, c_idx)
            set_cell_shading(cell, row_bg)
            set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx > 0 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            r = p.add_run(str(cell_value))
            r.font.name = 'Times New Roman'
            r.font.size = Pt(10.5)
            if c_idx == 0:
                r.font.bold = True

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(0)
    p_spacer.paragraph_format.space_after = Pt(6)

print("Base setup ready in generate_leader_report.py!")


# ==============================================================================
# PHẦN 1: TRANG BÌA & MỤC LỤC ĐỊNH HƯỚNG NHANH
# ==============================================================================
def build_cover_and_toc(doc):
    p_uni = doc.add_paragraph()
    p_uni.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_uni.paragraph_format.space_before = Pt(10)
    p_uni.paragraph_format.space_after = Pt(2)
    r_uni = p_uni.add_run("BỘ GIÁO DỤC VÀ ĐÀO TẠO — TRƯỜNG ĐẠI HỌC KHOA HỌC TỰ NHIÊN\nKHOA CÔNG NGHỆ THÔNG TIN")
    r_uni.font.name = 'Times New Roman'
    r_uni.font.size = Pt(12)
    r_uni.font.bold = True
    r_uni.font.color.rgb = RGBColor(70, 70, 70)

    p_star = doc.add_paragraph()
    p_star.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_star.paragraph_format.space_after = Pt(24)
    r_star = p_star.add_run("★★★")
    r_star.font.size = Pt(14)
    r_star.font.color.rgb = RGBColor(180, 83, 9)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(12)
    p_title.paragraph_format.space_after = Pt(8)
    r_title = p_title.add_run("BÁO CÁO NHIỆM VỤ NHÓM TRƯỞNG & KIẾN TRÚC HỆ THỐNG")
    r_title.font.name = 'Times New Roman'
    r_title.font.size = Pt(20)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(180, 83, 9)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(16)
    r_sub = p_sub.add_run("ĐỒ ÁN PHÁT TRIỂN ỨNG DỤNG WEB NÂNG CAO (PTUDWEBNC)\nĐỀ TÀI: CULINARY BLOG – NỀN TẢNG CHIA SẺ & KHÁM PHÁ CÔNG THỨC ẨM THỰC")
    r_sub.font.name = 'Times New Roman'
    r_sub.font.size = Pt(14)
    r_sub.font.bold = True
    r_sub.font.color.rgb = RGBColor(30, 64, 175)

    p_info = doc.add_paragraph()
    p_info.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_info.paragraph_format.space_before = Pt(20)
    p_info.paragraph_format.space_after = Pt(28)
    r_info = p_info.add_run(
        "Sinh viên thực hiện: NGUYỄN NHẤT MINH\n"
        "Vai trò: Nhóm trưởng (Team Leader) kiêm Kiến trúc sư hệ thống Backend\n"
        "Nhóm thực hiện: Nhóm 14\n"
        "Nền tảng công nghệ: .NET 10 Minimal APIs, Clean Architecture 4 tầng, EF Core 10, PostgreSQL 16 GIN Index, Redis 7, Next.js 16\n"
        "Thời gian thực hiện: Học kỳ I — Năm học 2026"
    )
    r_info.font.name = 'Times New Roman'
    r_info.font.size = Pt(12.5)
    r_info.font.italic = True
    r_info.font.color.rgb = RGBColor(55, 65, 81)

    add_callout_box(
        doc,
        "📌 HƯỚNG DẪN TRA CỨU NHANH BẰNG PHÍM TẮT TRONG MICROSOFT WORD:",
        [
            "Tài liệu được định dạng chuẩn phân cấp Heading 1, Heading 2, Heading 3.",
            "Nhấn tổ hợp phím [Ctrl + F] trên bàn phím, chọn thẻ 'Headings' (hoặc 'Điều hướng') ở thanh bên trái để xem cây thư mục và nhảy ngay đến mục cần đọc.",
            "Các khối mã nguồn được đóng khung màu xám chuyên nghiệp, có chỉ rõ đường dẫn file tương đối chính xác trong repository để nhóm trưởng tiện đối chiếu trực tiếp trên máy chiếu với giảng viên."
        ],
        bg_color="FEF3C7"
    )

    doc.add_page_break()

    # MỤC LỤC
    add_heading_1(doc, "MỤC LỤC ĐỊNH HƯỚNG BÁO CÁO BẢO VỆ ĐỒ ÁN")
    
    toc_items = [
        ("I. TỔNG QUAN VAI TRÒ & DANH MỤC NHIỆM VỤ CỦA NHÓM TRƯỞNG NGUYỄN NHẤT MINH", "Trang 3"),
        ("   1.1. Tuyên ngôn trách nhiệm của Nhóm trưởng (Team Leader Statement)", "Trang 3"),
        ("   1.2. Danh mục 6 khối nhiệm vụ kỹ thuật cốt lõi trực tiếp đảm nhận", "Trang 4"),
        ("II. GIẢI THÍCH CHI TIẾT CÁCH HOẠT ĐỘNG CỦA CÁC PHẦN ĐẢM NHẬN (CƠ CHẾ VẬN HÀNH)", "Trang 6"),
        ("   2.1. Cơ chế vận hành Clean Architecture 4 tầng & CQRS MediatR Pipeline", "Trang 6"),
        ("   2.2. Cơ chế Xác thực Stateless JWT + Refresh Token Rotation & Theft Detection", "Trang 8"),
        ("   2.3. Cơ chế Phân quyền Resource-based Authorization chống lỗ hổng BOLA / IDOR", "Trang 10"),
        ("   2.4. Cơ chế Full-Text Search PostgreSQL với GIN Index & unaccent tiếng Việt", "Trang 11"),
        ("   2.5. Cơ chế giải quyết triệt để Cartesian Explosion với .AsSplitQuery()", "Trang 13"),
        ("   2.6. Cơ chế kiểm soát xung đột đồng thời (Optimistic Concurrency) với xmin", "Trang 14"),
        ("   2.7. Cơ chế Caching phân tán Redis 7 (Cache-Aside Pattern) qua Pipeline Behavior", "Trang 15"),
        ("   2.8. Cơ chế Nhật ký kiểm toán tự động (Audit Log Diff JSONB) qua EF Core Interceptor", "Trang 17"),
        ("   2.9. Cơ chế Kiểm thử tự động với Testcontainers (24 Unit Tests + 47 Integration Tests)", "Trang 18"),
        ("III. BẰNG CHỨNG MÃ NGUỒN THỰC TẾ & PHÂN TÍCH TỪNG DÒNG CODE CỐT LÕI", "Trang 20"),
        ("   3.1. JwtService.cs: Sinh Access Token HMAC-SHA256 & Refresh Token ngẫu nhiên 64 bytes", "Trang 20"),
        ("   3.2. RecipeAuthorizationHandler.cs: Kiểm tra quyền Admin & chính chủ AuthorId", "Trang 22"),
        ("   3.3. RecipeSearchExtensions.cs: GIN Index & SearchVector unaccent tiếng Việt", "Trang 24"),
        ("   3.4. CulinaryBlogDbContext.cs: Cấu hình xmin làm ConcurrencyToken IsRowVersion()", "Trang 25"),
        ("   3.5. RateLimitingExtensions.cs: TokenBucketLimiter 200 req/min & FixedWindowLimiter", "Trang 26"),
        ("   3.6. AuditLogInterceptor.cs: Bắt sự kiện SaveChanges, lọc nhạy cảm, lưu JSONB Diff", "Trang 28"),
        ("   3.7. QueryCacheBehavior.cs: Pipeline Behavior tự động nạp/đọc Redis Cache", "Trang 29"),
        ("IV. HƯỚNG DẪN NHÓM TRƯỞNG GIẢI THÍCH PHẦN VIỆC CỦA TỪNG THÀNH VIÊN VỚI GIẢNG VIÊN", "Trang 31"),
        ("   4.1. Hướng dẫn phong thái Leader khi báo cáo phân công công việc", "Trang 31"),
        ("   4.2. Thành viên Nguyễn Trung Hiếu (Backend Core Business & Media Lead)", "Trang 32"),
        ("   4.3. Thành viên Nguyễn Đoàn Gia Huy (Frontend Architecture Lead)", "Trang 34"),
        ("   4.4. Thành viên Phạm Minh Khải (Admin Dashboard & Form Lead)", "Trang 36"),
        ("   4.5. Ma trận phân công công việc & Tọa độ mã nguồn chi tiết của 4 thành viên", "Trang 38"),
        ("V. ĐỊNH HƯỚNG & CÁCH THỨC MỞ RỘNG DỰ ÁN TRONG TƯƠNG LAI (EXTENSIBILITY ROADMAP)", "Trang 40"),
        ("   5.1. Đồng bộ hóa lưu trữ Bình luận & Đánh giá sao xuống PostgreSQL", "Trang 40"),
        ("   5.2. Mở rộng API Endpoints cho Favorites & Collections đồng bộ đa thiết bị", "Trang 41"),
        ("   5.3. Tích hợp Background Worker gửi Email thực tế (RabbitMQ / Hangfire + SendGrid)", "Trang 42"),
        ("   5.4. Image Processing Pipeline tự động cắt kích thước ảnh (ImageSharp)", "Trang 43"),
        ("   5.5. Lộ trình nâng cấp từ Modular Monolith sang Microservices khi chịu tải lớn", "Trang 44"),
        ("VI. BỘ KỊCH BẢN VẤN ĐÁP THỦ KHOA CHO NHÓM TRƯỞNG TRƯỚC HỘI ĐỒNG (10 CÂU HỎI HÓC BÚA)", "Trang 46")
    ]

    for title, pg in toc_items:
        p_t = doc.add_paragraph()
        p_t.paragraph_format.space_after = Pt(3)
        p_t.paragraph_format.line_spacing = 1.15
        r_txt = p_t.add_run(title)
        r_txt.font.name = 'Times New Roman'
        r_txt.font.size = Pt(11)
        if "I." in title or "II." in title or "III." in title or "IV." in title or "V." in title or "VI." in title:
            r_txt.font.bold = True
            r_txt.font.color.rgb = RGBColor(180, 83, 9)
        else:
            r_txt.font.color.rgb = RGBColor(55, 65, 81)

    doc.add_page_break()



# ==============================================================================
# PHẦN 2: TỔNG QUAN VAI TRÒ & DANH MỤC NHIỆM VỤ
# ==============================================================================
def build_section_1_overview(doc):
    add_heading_1(doc, "I. TỔNG QUAN VAI TRÒ & DANH MỤC NHIỆM VỤ CỦA NHÓM TRƯỞNG NGUYỄN NHẤT MINH")

    add_heading_2(doc, "1.1. Tuyên ngôn trách nhiệm của Nhóm trưởng (Team Leader Statement)")
    add_para(
        doc,
        "Trong dự án xây dựng nền tảng Culinary Blog (Nhóm 14 – PTUDWEBNC), em là Nguyễn Nhất Minh, đảm nhận vai trò Nhóm trưởng kiêm Kiến trúc sư hệ thống Backend (Backend Lead & System Architect). "
        "Trách nhiệm cao nhất của em là chịu trách nhiệm toàn diện về tính đúng đắn, tính ổn định, hiệu năng và bảo mật của toàn bộ hệ thống từ mã nguồn, cơ sở dữ liệu đến môi trường vận hành."
    )
    add_para(
        doc,
        "Phương châm thiết kế của em là 'Kiến trúc sạch (Clean Architecture), Bảo mật từ gốc (Secure by Design), Hiệu năng cao (High Performance) và Kiểm thử nghiêm ngặt (Zero Regression)'. "
        "Thay vì chạy theo số lượng tính năng bề nổi nhưng chắp vá, em dành ưu tiên hàng đầu để xây dựng một khung kiến trúc chuẩn mực, tuân thủ nguyên lý SOLID, phân tách ranh giới rõ ràng giữa 4 tầng nghiệp vụ, "
        "đảm bảo hệ thống có thể dễ dàng mở rộng thành cụm Microservices khi quy mô người dùng tăng vọt trong tương lai."
    )

    add_heading_2(doc, "1.2. Danh mục 6 khối nhiệm vụ kỹ thuật cốt lõi trực tiếp đảm nhận")
    
    tasks = [
        ("1. Thiết kế Kiến trúc Solution & Điều phối Luồng nghiệp vụ:",
         "Khởi tạo Solution .NET 10 Minimal APIs theo chuẩn Clean Architecture 4 tầng phân tách nghiêm ngặt: Domain, Application, Infrastructure và API. "
         "Thiết lập mô hình CQRS (Command Query Responsibility Segregation) thông qua MediatR và cài đặt hệ thống Pipeline Behaviors (ValidationBehavior, LoggingBehavior, QueryCacheBehavior) "
         "để xử lý các mối quan tâm liên tầng (Cross-cutting Concerns) một cách tự động, sạch sẽ và nhất quán."),
        
        ("2. Thiết kế Cơ sở Dữ liệu & Tối ưu Hóa Truy vấn PostgreSQL 16:",
         "Thiết kế toàn bộ mô hình dữ liệu quan hệ (ERD) trên PostgreSQL 16 thông qua Entity Framework Core 10. "
         "Xây dựng chỉ mục chuyên sâu GIN Index kết hợp hàm bóc tách dấu thanh unaccent() để xử lý bài toán Full-Text Search tiếng Việt không dấu. "
         "Cấu hình AsSplitQuery() để triệt tiêu hiện tượng bùng nổ dữ liệu Cartesian Explosion khi truy vấn món ăn kèm các tập hợp con. "
         "Kiểm soát xung đột đồng thời (Optimistic Concurrency Control) dựa trên cột hệ thống xmin của PostgreSQL."),

        ("3. Xây dựng Khung Bảo mật, Xác thực & Phân quyền Toàn diện:",
         "Triển khai cơ chế xác thực kép Stateless JWT Access Token (hạn 15 phút, ký thuật toán HMAC-SHA256) và Refresh Token (hạn 7 ngày, sinh bằng CSPRNG và băm SHA-256 lưu DB). "
         "Cài đặt thuật toán xoay vòng khóa phiên (Token Rotation) và cơ chế phát hiện đánh cắp token (Token Theft Detection). "
         "Thiết lập phân quyền theo vai trò (RBAC) kết hợp phân quyền theo tài nguyên (Resource-based Authorization qua RecipeAuthorizationHandler) để triệt tiêu hoàn toàn lỗ hổng BOLA / IDOR. "
         "Tích hợp Rate Limiting (Token Bucket & Fixed Window Limiters) và Security Headers Middleware."),

        ("4. Tích hợp Hệ thống Caching Phân tán Redis & Nhật ký Kiểm toán:",
         "Kết nối máy chủ Redis 7 làm Distributed Cache (IDistributedCache) theo mô hình Cache-Aside thông qua QueryCacheBehavior cho các truy vấn danh mục và công thức. "
         "Cài đặt cơ chế tự động xóa bộ nhớ đệm (Cache Invalidation) khi phát sinh các lệnh Command thay đổi dữ liệu. "
         "Xây dựng AuditLogInterceptor bắt tự động sự kiện SaveChangesAsync() để ghi lại nhật ký biến động dữ liệu JSONB Diff lưu vào PostgreSQL."),

        ("5. Thiết lập Hạ tầng Kiểm thử Tự động với Testcontainers (71 Tests Passed 100%):",
         "Thiết kế chiến lược kiểm thử tự động toàn diện: 24 bài Unit Tests (kiểm tra nghiệp vụ độc lập bằng Mock/NSubstitute) và 47 bài Integration Tests (chạy trên môi trường container PostgreSQL và MinIO thật thông qua Testcontainers). "
         "Đảm bảo tỷ lệ kiểm thử thành công 100% trước khi triển khai."),

        ("6. Quản trị Dự án, Phân chia Công việc & Chuẩn hóa Dữ liệu Thực tế:",
         "Thiết lập quy trình làm việc Git Flow, tạo và đánh giá Pull Request trên GitHub nhánh main. "
         "Phân chia ranh giới công việc rõ ràng cho 3 thành viên: Nguyễn Trung Hiếu (Media & Recipe Business), Nguyễn Đoàn Gia Huy (Frontend Next.js 16), Phạm Minh Khải (Admin Dashboard & Form Wizard). "
         "Trực tiếp thiết kế và nạp bộ dữ liệu thực tế gồm 12 Chuyên mục ẩm thực và 55 Công thức món ăn Việt Nam chuẩn chỉnh, loại bỏ hoàn toàn dữ liệu giả ngẫu nhiên.")
    ]

    for prefix, desc in tasks:
        add_bullet(doc, prefix + " ", desc)

    add_callout_box(
        doc,
        "⚡ TÓM TẮT TRẢ LỜI 30 GIÂY VỚI GIẢNG VIÊN VỀ VAI TRÒ NHÓM TRƯỞNG:",
        [
            "Em chịu trách nhiệm thiết kế toàn bộ Kiến trúc Backend Clean Architecture 4 tầng (.NET 10 Minimal APIs) và Cơ sở dữ liệu PostgreSQL 16.",
            "Em trực tiếp giải quyết 5 bài toán kỹ thuật nặng nhất: (1) Full-Text Search tiếng Việt GIN unaccent; (2) Chống Cartesian Explosion bằng AsSplitQuery; (3) Bảo mật JWT Token Rotation + Chống BOLA; (4) Redis Cache-Aside; (5) Xây dựng 71 bài automated tests trên Testcontainers.",
            "Em điều phối 3 bạn thành viên làm đúng tiến độ theo đúng module đã phân công."
        ],
        bg_color="ECFDF5",
        title_color=RGBColor(4, 120, 87)
    )

# ==============================================================================
# PHẦN 3: GIẢI THÍCH CHI TIẾT CÁCH HOẠT ĐỘNG CỦA CÁC PHẦN ĐẢM NHẬN
# ==============================================================================
def build_section_2_mechanisms(doc):
    add_heading_1(doc, "II. GIẢI THÍCH CHI TIẾT CÁCH HOẠT ĐỘNG CỦA CÁC PHẦN ĐẢM NHẬN (CƠ CHẾ VẬN HÀNH)")

    add_heading_2(doc, "2.1. Cơ chế vận hành Clean Architecture 4 tầng & CQRS MediatR Pipeline")
    add_para(
        doc,
        "Kiến trúc của Culinary Blog được xây dựng dựa trên Clean Architecture (Kiến trúc củ hành) kết hợp nguyên lý Đảo ngược phụ thuộc (Dependency Inversion Principle - DIP). "
        "Mọi sự phụ thuộc mã nguồn chỉ được phép hướng vào bên trong: Domain là tầng lõi trong cùng, kế tiếp là Application, ngoài cùng là Infrastructure và Presentation (API)."
    )
    
    add_bullet(doc, "Tầng Domain (Lõi trong cùng): ", "Chứa các Enterprise Business Rules: Các Entity (Recipe, ApplicationUser, Category, RecipeStep, RecipeIngredient, AuditLog), Value Objects (NutritionInfo), Enums (RecipeStatus, DifficultyLevel), Domain Events và Domain Exceptions. Tầng này có Zero Dependency (hoàn toàn không tham chiếu bất kỳ thư viện bên ngoài hay cơ sở dữ liệu nào).")
    add_bullet(doc, "Tầng Application (Ứng dụng nghiệp vụ): ", "Chứa Use Cases của ứng dụng theo mô hình CQRS (Command Query Responsibility Segregation). Các thao tác thay đổi dữ liệu được đóng gói thành Command (CreateRecipeCommand, UpdateRecipeCommand), các thao tác đọc dữ liệu được đóng gói thành Query (GetRecipesQuery, GetRecipeBySlugQuery). Tầng này định nghĩa các Interface (IRecipeRepository, ICurrentUserService, ICacheService, IJwtService) nhưng không hề cài đặt chi tiết kỹ thuật.")
    add_bullet(doc, "Tầng Infrastructure (Hạ tầng kỹ thuật): ", "Hiện thực (implement) toàn bộ interface do Application khai báo: CulinaryBlogDbContext (EF Core 10 PostgreSQL), MinioStorageService (S3 Object Storage), RedisCacheService (IDistributedCache), JwtService (System.IdentityModel.Tokens.Jwt), SaveChanges Interceptors.")
    add_bullet(doc, "Tầng API (Điểm đón nhận HTTP): ", "Sử dụng ASP.NET Core 10 Minimal APIs để ánh xạ các HTTP Endpoints (/api/v1/recipes, /api/v1/auth) thành các Command/Query gửi vào IMediator. Đăng ký Dependency Injection và cấu hình Middlewares (SecurityHeaders, ExceptionHandling, RateLimiting).")

    add_para(
        doc,
        "Luồng tuần tự khi 1 Request đi qua MediatR Pipeline:",
        bold_prefix="Quy trình thực thi 1 Request: "
    )
    add_para(
        doc,
        "1. Client gửi HTTP POST /api/v1/recipes -> API Endpoint nhận payload và tạo đối tượng CreateRecipeCommand.\n"
        "2. API gọi _mediator.Send(command) -> Request đi vào chuỗi MediatR Pipeline Behaviors theo thứ tự:\n"
        "   • Bước A - ValidationBehavior: Tự động quét toàn bộ FluentValidation Validators. Nếu vi phạm (ví dụ thiếu tiêu đề, thời gian nấu âm), lập tức ném ValidationException trả về HTTP 400 Bad Request ngay tại tầng ứng dụng mà không cần chạm vào DB.\n"
        "   • Bước B - LoggingBehavior: Ghi log thời gian bắt đầu và kết thúc xử lý qua Serilog để phục vụ đo lường hiệu năng.\n"
        "   • Bước C - QueryCacheBehavior: (Dành cho Query) Kiểm tra cache Redis. Nếu Cache Hit, trả ngay kết quả; nếu Cache Miss, gọi handler rồi lưu kết quả vào Redis.\n"
        "3. Request đến Handler: Handler thực thi nghiệp vụ, gọi Repository/DbContext để lưu trữ CSDL trong một ACID Transaction.\n"
        "4. SaveChanges Interceptor: Tự động ghi vết AuditLog Diff dạng JSONB trước khi hoàn tất commit xuống PostgreSQL.\n"
        "5. Handler trả về DTO qua Mapster: Client nhận HTTP 201 Created kèm dữ liệu đã được làm sạch (không lộ thông tin nhạy cảm của Entity)."
    )

    add_heading_2(doc, "2.2. Cơ chế Xác thực Stateless JWT + Refresh Token Rotation & Theft Detection")
    add_para(
        doc,
        "Để hệ thống đạt khả năng mở rộng không giới hạn (Stateless Scalability), nhóm không sử dụng lưu trữ phiên truyền thống trên RAM của máy chủ (Server-side Session) mà áp dụng cơ chế xác thực bằng JSON Web Token (JWT) kết hợp cơ chế kiểm soát phiên Refresh Token lưu trong PostgreSQL."
    )
    add_bullet(doc, "1. Bản chất Stateless của Access Token: ", "Access Token có thời hạn sống ngắn (15 phút). Trong Payload chứa đầy đủ Claims danh tính (sub, email, role, displayName). Máy chủ chỉ cần dùng khóa bí mật (SymmetricSecurityKey) kiểm tra chữ ký số HMAC-SHA256 là xác thực được ngay lập tức với chi phí 0ms, không tốn bất kỳ truy vấn CSDL nào.")
    add_bullet(doc, "2. Giải quyết bài toán thu hồi token bằng Refresh Token: ", "Khi Access Token hết hạn, Client không bắt người dùng đăng nhập lại mà gửi Refresh Token lên endpoint /api/v1/auth/refresh. Refresh Token được sinh ngẫu nhiên 64 bytes bằng thuật toán mật mã học an toàn (RandomNumberGenerator), sau đó được băm SHA-256 lưu trong bảng RefreshTokens của PostgreSQL kèm thời hạn 7 ngày.")
    add_bullet(doc, "3. Cơ chế Xoay vòng phiên (Token Rotation): ", "Mỗi Refresh Token chỉ được phép sử dụng duy nhất một lần (Single-use). Khi Client gọi API refresh thành công, hệ thống lập tức đánh dấu token cũ là RevokedAt = UtcNow, đồng thời phát hành một cặp Access Token mới và Refresh Token mới.")
    add_bullet(doc, "4. Cơ chế Phát hiện Đánh cắp Token (Token Theft Detection): ", "Nếu kẻ tấn công đánh cắp được Refresh Token cũ và cố tình gửi lên máy chủ sau khi token đó đã bị Revoked, hệ thống kiểm tra thấy RevokedAt != null. Ngay lập tức, hệ thống phát hiện đây là hành vi xâm nhập trái phép và kích hoạt quy trình bảo vệ: Thu hồi (Revoke) TOÀN BỘ chuỗi Refresh Tokens của tài khoản đó trong cơ sở dữ liệu. Kẻ tấn công lẫn nạn nhân đều bị ngắt phiên lập tức và buộc phải đăng nhập lại bằng mật khẩu.")

    add_heading_2(doc, "2.3. Cơ chế Phân quyền Resource-based Authorization chống lỗ hổng BOLA / IDOR")
    add_para(
        doc,
        "Trong các hệ thống phân quyền thông thường, lập trình viên thường chỉ kiểm tra vai trò người dùng (Role-based Access Control - RBAC) bằng thuộc tính [Authorize(Roles = 'Author')]. "
        "Tuy nhiên, nếu chỉ dừng lại ở RBAC, hệ thống sẽ dính phải lỗ hổng nghiêm trọng nhất trong Top 10 OWASP API Security: Lỗ hổng BOLA (Broken Object Level Authorization) hay IDOR. "
        "Kẻ tấn công có tài khoản Author A có thể gửi request PUT /api/v1/recipes/10 để sửa hoặc xóa công thức của Author B chỉ bằng cách đổi ID trên URL."
    )
    add_para(
        doc,
        "Để triệt tiêu hoàn toàn lỗ hổng này, em đã thiết kế cơ chế Phân quyền dựa trên tài nguyên (Resource-based Authorization) thông qua class RecipeAuthorizationHandler. "
        "Khi có yêu cầu cập nhật, xóa, xuất bản hoặc lưu trữ công thức, hệ thống thực hiện kiểm tra 2 điều kiện chặt chẽ:\n"
        "• Điều kiện 1: Người dùng có Role là 'Admin' hay không? Nếu là Admin, cấp quyền ngay lập tức (context.Succeed).\n"
        "• Điều kiện 2: Nếu không phải Admin, trích xuất UserId từ Claims (sub / NameIdentifier) của JWT đã xác thực, rồi so sánh trực tiếp với trường AuthorId của thực thể Recipe trong CSDL (string.Equals(resource.AuthorId, userId)). Nếu không trùng khớp, hệ thống từ chối và trả về HTTP 403 Forbidden."
    )

    add_heading_2(doc, "2.4. Cơ chế Full-Text Search PostgreSQL với GIN Index & unaccent tiếng Việt")
    add_para(
        doc,
        "Tìm kiếm dữ liệu ẩm thực tiếng Việt là một thách thức lớn vì tiếng Việt có hệ thống dấu thanh phức tạp (sắc, huyền, hỏi, ngã, nặng) và người dùng thường có thói quen gõ không dấu (ví dụ gõ 'bo kho' để tìm 'Bò kho bánh mì')."
    )
    add_para(
        doc,
        "Nếu sử dụng câu lệnh LIKE '%bo kho%' hoặc ILIKE, PostgreSQL bắt buộc phải thực hiện quét tuần tự toàn bộ bảng (Sequential Scan) với độ phức tạp O(N). "
        "Khi cơ sở dữ liệu phình to lên hàng trăm ngàn công thức, truy vấn LIKE sẽ làm nghẽn CPU máy chủ và thời gian phản hồi kéo dài hàng giây."
    )
    add_para(
        doc,
        "Giải pháp kỹ thuật của em trong dự án:\n"
        "1. Kích hoạt extension unaccent trong PostgreSQL: Extension này cung cấp hàm unaccent(text) loại bỏ toàn bộ dấu thanh tiếng Việt.\n"
        "2. Tạo cột tính toán lưu trữ SearchVector: Trong RecipeConfiguration, em khai báo cột SearchVector dạng tsvector tự động cập nhật mỗi khi Title hoặc Description thay đổi:\n"
        "   to_tsvector('simple', unaccent(coalesce(\'Title\', '') || ' ' || coalesce(\'Description\', '')))\n"
        "   Việc chọn từ điển 'simple' đảm bảo các từ tiếng Việt sau khi bóc tách dấu không bị áp dụng các quy tắc stemming của tiếng Anh (như cắt đuôi s, ed, ing) làm sai lệch từ khóa.\n"
        "3. Đánh chỉ mục GIN (Generalized Inverted Index): Chỉ mục đảo GIN lập chỉ mục cho từng từ đơn lẻ. Khi tìm kiếm, thuật toán nhảy trực tiếp vào vị trí con trỏ B-Tree với độ phức tạp O(1), thời gian truy vấn chỉ mất dưới 10ms cho toàn bộ 55 công thức và dễ dàng scale lên hàng triệu bài viết."
    )

    add_heading_2(doc, "2.5. Cơ chế giải quyết triệt để Cartesian Explosion với .AsSplitQuery()")
    add_para(
        doc,
        "Trong ứng dụng Culinary Blog, một công thức nấu ăn (Recipe) có mối quan hệ một-nhiều (1-N) với 3 bảng con: Danh sách nguyên liệu (RecipeIngredients), Các bước chế biến (RecipeSteps) và Bộ sưu tập ảnh (RecipeImages). "
        "Khi người dùng mở trang chi tiết món ăn, API cần nạp đồng thời toàn bộ dữ liệu này."
    )
    add_para(
        doc,
        "Vấn đề Cartesian Explosion (Bùng nổ tích Descartes):\n"
        "Mặc định trong EF Core, khi ta viết .Include(r => r.Ingredients).Include(r => r.Steps).Include(r => r.Images), EF Core sẽ sinh ra 1 câu lệnh SQL duy nhất chứa nhiều mệnh đề LEFT JOIN lồng nhau. "
        "Kết quả là số dòng trả về từ CSDL về API sẽ bị nhân theo cấp số nhân: 1 món ăn x 10 nguyên liệu x 15 bước làm x 3 ảnh = 450 dòng dữ liệu! "
        "Trong 450 dòng đó, toàn bộ thông tin của bảng cha (Tiêu đề, Mô tả, Hướng dẫn nấu, Dinh dưỡng) bị lặp đi lặp lại 450 lần truyền qua mạng mạng, gây lãng phí băng thông nghiêm trọng và khiến bộ giải mã JSON trên server bị tràn RAM."
    )
    add_para(
        doc,
        "Giải pháp kỹ thuật đã áp dụng:\n"
        "Em cấu hình áp dụng .AsSplitQuery() trong truy vấn chi tiết công thức (GetRecipeBySlugQueryHandler). "
        "EF Core sẽ tách thành 4 câu lệnh SELECT độc lập:\n"
        "• Câu 1: SELECT * FROM Recipes WHERE Slug = @slug (1 dòng)\n"
        "• Câu 2: SELECT * FROM RecipeIngredients WHERE RecipeId = @id (10 dòng)\n"
        "• Câu 3: SELECT * FROM RecipeSteps WHERE RecipeId = @id (15 dòng)\n"
        "• Câu 4: SELECT * FROM RecipeImages WHERE RecipeId = @id (3 dòng)\n"
        "Tổng số dòng dữ liệu truyền qua mạng chỉ là 1 + 10 + 15 + 3 = 29 dòng (giảm tới 93% dữ liệu rác so với 450 dòng). EF Core tự động ghép các collection con vào thực thể cha trong bộ nhớ RAM với thời gian chỉ vài mili-giây."
    )

    add_heading_2(doc, "2.6. Cơ chế kiểm soát xung đột đồng thời (Optimistic Concurrency) với xmin")
    add_para(
        doc,
        "Khi hệ thống có nhiều tác giả (Author) và quản trị viên (Admin) cùng quản lý nội dung, bài toán tranh chấp dữ liệu khi cập nhật đồng thời (Lost Update Problem) là điều bắt buộc phải xử lý. "
        "Ví dụ: Admin A đang chỉnh sửa tiêu đề món ăn lúc 10h00, cùng lúc đó Tác giả B mở món ăn đó và chỉnh sửa lại nguyên liệu lúc 10h01. Nếu không có cơ chế khóa, người bấm Lưu sau sẽ vô tình ghi đè và làm mất sạch các sửa đổi của người bấm trước."
    )
    add_para(
        doc,
        "Em chọn giải pháp Khóa lạc quan (Optimistic Concurrency Control) thay vì Khóa bi quan (Pessimistic Lock - khóa cứng dòng dữ liệu) vì ứng dụng web đọc nhiều hơn ghi, khóa bi quan sẽ gây nghẽn kết nối và deadlock."
    )
    add_para(
        doc,
        "Cơ chế xmin của PostgreSQL trong Culinary Blog:\n"
        "Mỗi hàng trong bảng PostgreSQL đều có một cột hệ thống ẩn tên là xmin (chứa Transaction ID của giao tác gần nhất làm thay đổi dòng đó). "
        "Trong DbContext, em cấu hình property RowVersion ánh xạ với cột xmin này thông qua .IsRowVersion().\n"
        "Khi thực hiện lệnh UPDATE, EF Core tự động chèn thêm điều kiện: WHERE Id = @id AND xmin = @originalXmin.\n"
        "Nếu dữ liệu trong DB đã bị ai đó sửa trước, giá trị xmin hiện tại đã thay đổi. Câu lệnh UPDATE trả về số dòng tác động là 0. "
        "EF Core lập tức phát hiện và ném ra ngoại lệ DbUpdateConcurrencyException. Global Exception Middleware bắt ngoại lệ này và trả về mã HTTP 409 Conflict thông báo cho người dùng biết dữ liệu đã có phiên bản mới hơn, yêu cầu tải lại trang để xem nội dung cập nhật."
    )

    add_heading_2(doc, "2.7. Cơ chế Caching phân tán Redis 7 (Cache-Aside Pattern) qua Pipeline Behavior")
    add_para(
        doc,
        "Dữ liệu của trang web ẩm thực có đặc thù là 'Đọc cực nhiều nhưng Ghi ít' (Read-heavy). Ví dụ danh sách 12 danh mục món ăn hoặc danh sách 55 công thức trang chủ có hàng vạn lượt xem mỗi ngày nhưng chỉ thay đổi khi có bài mới. "
        "Nếu mỗi request đều truy vấn xuống PostgreSQL, cơ sở dữ liệu sẽ nhanh chóng bị quá tải."
    )
    add_para(
        doc,
        "Em đã tích hợp Redis 7 làm Distributed Cache theo mô hình Cache-Aside thông qua QueryCacheBehavior trong MediatR:\n"
        "• Khi có Query gửi vào MediatR (ví dụ GetCategoriesQuery), nếu Query implement interface ICacheableQuery, pipeline behavior sẽ tự động kiểm tra Redis trước.\n"
        "• Trường hợp Cache Hit (Có sẵn trong Redis): Trả về dữ liệu ngay lập tức với độ trễ chỉ 1–2ms qua socket mạng, giảm 100% tải cho DB.\n"
        "• Trường hợp Cache Miss (Chưa có trong Redis): Pipeline cho phép request chạy xuống CSDL PostgreSQL, lấy kết quả, tự động ghi vào Redis với thời gian sống (TTL ví dụ 15–60 phút), sau đó mới trả về cho Client.\n"
        "• Cơ chế Cache Invalidation (Làm mới cache): Khi có bất kỳ Command nào làm thay đổi dữ liệu (như CreateCategoryCommand, UpdateRecipeCommand), hệ thống tự động xóa cache key tương ứng trên Redis, đảm bảo người dùng xem lần sau sẽ nhận dữ liệu mới nhất."
    )

    add_heading_2(doc, "2.8. Cơ chế Nhật ký kiểm toán tự động (Audit Log Diff JSONB) qua EF Core Interceptor")
    add_para(
        doc,
        "Hệ thống quản trị yêu cầu phải biết chính xác ai đã thay đổi dữ liệu gì, vào thời điểm nào, và dữ liệu trước/sau khi sửa khác nhau ra sao để phục vụ công tác thanh tra và khắc phục sự cố."
    )
    add_para(
        doc,
        "Thay vì viết code ghi log thủ công ở từng API endpoint, em đã xây dựng AuditLogInterceptor kế thừa từ SaveChangesInterceptor của EF Core:\n"
        "• Trước khi SaveChangesAsync() ghi xuống PostgreSQL, Interceptor can thiệp vào ChangeTracker của EF Core.\n"
        "• Nó quét qua toàn bộ các thực thể đang ở trạng thái Added, Modified hoặc Deleted.\n"
        "• Tự động lọc bỏ các trường nhạy cảm (như PasswordHash, SecurityStamp, ConcurrencyStamp) để không bị lộ bảo mật.\n"
        "• Với các thực thể bị Modified, nó so sánh OriginalValue và CurrentValue của từng thuộc tính, đóng gói thành chuỗi JSON dạng Diff (Ví dụ: {'Title': {'Old': 'Cơm chiên', 'New': 'Cơm chiên dương châu'}}).\n"
        "• Tạo bản ghi AuditLog mới lưu vào bảng AuditLogs với kiểu dữ liệu JSONB trong PostgreSQL, ghi nhận UserId, Action (Create/Update/Delete), Tên bảng và Timestamp. Toàn bộ diễn ra trong cùng một giao tác ACID với dữ liệu chính."
    )

    add_heading_2(doc, "2.9. Cơ chế Kiểm thử tự động với Testcontainers (24 Unit Tests + 47 Integration Tests)")
    add_para(
        doc,
        "Để đảm bảo chất lượng phần mềm không bao giờ bị thụt lùi (Zero Regression), em đã thiết kế hệ thống kiểm thử tự động toàn diện gồm 2 tầng:\n"
        "• Tầng 1: 24 bài Unit Tests (CulinaryBlog.UnitTests): Kiểm tra các quy tắc nghiệp vụ độc lập như thuật toán sinh và kiểm tra mật khẩu, quy tắc xuất bản công thức (phải có đủ nguyên liệu, bước nấu và ảnh đại diện), quy tắc phân trang và sắp xếp. Sử dụng Mock/NSubstitute để cô lập các phụ thuộc bên ngoài.\n"
        "• Tầng 2: 47 bài Integration Tests (CulinaryBlog.IntegrationTests): Kiểm tra tính toàn vẹn end-to-end của các API endpoints thông qua WebApplicationFactory. Điểm đặc biệt là thay vì dùng InMemoryDatabase (vốn có nhiều sai lệch và không hỗ trợ JSONB, GIN, unaccent của PostgreSQL), em sử dụng thư viện Testcontainers.\n"
        "Khi chạy dotnet test, Testcontainers sẽ tự động khởi động một container Docker chạy PostgreSQL 16 thật và MinIO thật, chạy toàn bộ migration, nạp dữ liệu thử nghiệm, gửi request HTTP kiểm tra và tự động tiêu hủy container sau khi test xong. Nhờ đó, 100% các bài test phản ánh chính xác hành vi thực tế trên môi trường Production."
    )



# ==============================================================================
# PHẦN 4: BẰNG CHỨNG MÃ NGUỒN THỰC TẾ & PHÂN TÍCH TỪNG DÒNG CODE CỐT LÕI
# ==============================================================================
def build_section_3_code_evidence(doc):
    add_heading_1(doc, "III. BẰNG CHỨNG MÃ NGUỒN THỰC TẾ & PHÂN TÍCH TỪNG DÒNG CODE CỐT LÕI")
    add_para(
        doc,
        "Dưới đây là các đoạn mã nguồn quan trọng nhất do em (Nguyễn Nhất Minh) trực tiếp thiết kế và cài đặt trong hệ thống Backend. "
        "Mỗi đoạn code đều được trích dẫn chính xác vị trí file, kèm phân tích chi tiết từng dòng code trọng tâm để chứng minh tính thực tế và độ sâu kỹ thuật của đồ án."
    )

    # 3.1. JwtService.cs
    add_heading_2(doc, "3.1. JwtService.cs: Sinh Access Token HMAC-SHA256 & Refresh Token ngẫu nhiên 64 bytes")
    add_para(
        doc,
        "Đoạn mã chịu trách nhiệm đóng gói toàn bộ thông tin định danh và vai trò của người dùng vào JWT Payload, ký số bằng thuật toán đối xứng HMAC-SHA256 và sinh chuỗi Refresh Token ngẫu nhiên bảo mật cao."
    )
    code_jwt = """public string GenerateAccessToken(ApplicationUser user, IList<string> roles)
{
    var secretKey = _configuration["Jwt:SigningKey"] ?? DefaultSigningKey;
    var securityKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(secretKey));
    var credentials = new SigningCredentials(securityKey, SecurityAlgorithms.HmacSha256);

    var claims = new List<Claim>
    {
        new(JwtRegisteredClaimNames.Sub, user.Id),
        new(ClaimTypes.NameIdentifier, user.Id),
        new(JwtRegisteredClaimNames.Email, user.Email ?? string.Empty),
        new(JwtRegisteredClaimNames.Jti, Guid.NewGuid().ToString()),
        new("displayName", user.DisplayName),
        new("avatar", user.AvatarUrl ?? string.Empty)
    };

    foreach (var role in roles.Where(r => !string.IsNullOrWhiteSpace(r)).Distinct())
    {
        claims.Add(new Claim("role", role));
        claims.Add(new Claim(ClaimTypes.Role, role));
    }

    var token = new JwtSecurityToken(
        issuer: _configuration["Jwt:Issuer"] ?? "CulinaryBlog",
        audience: _configuration["Jwt:Audience"] ?? "CulinaryBlogClient",
        claims: claims,
        expires: DateTime.UtcNow.AddMinutes(15), // Hạn ngắn 15 phút
        signingCredentials: credentials);

    return new JwtSecurityTokenHandler().WriteToken(token);
}

public string GenerateRefreshToken()
{
    var randomNumber = new byte[64];
    using var rng = RandomNumberGenerator.Create();
    rng.GetBytes(randomNumber); // Sinh 64 bytes ngẫu nhiên chuẩn mật mã
    return Convert.ToBase64String(randomNumber);
}"""
    add_code_block(doc, code_jwt, "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Services/JwtService.cs (Dòng 22 - 67)")
    
    add_callout_box(
        doc,
        "🔍 GIẢI THÍCH CHI TIẾT TỪNG DÒNG CODE CHÍNH TRONG JWTSERVICE.CS:",
        [
            "Dòng 31-32: Khởi tạo SymmetricSecurityKey từ chuỗi bí mật và chỉ định SigningCredentials với thuật toán SecurityAlgorithms.HmacSha256, đảm bảo tính toàn vẹn của token không thể bị giả mạo.",
            "Dòng 34-43: Đóng gói các Claims cơ bản: Sub và NameIdentifier lưu UserId, Email lưu địa chỉ thư điện tử, Jti (JWT ID) lưu Guid ngẫu nhiên chống tấn công Replay Attack, và displayName để giao diện hiển thị mà không cần query thêm API.",
            "Dòng 45-49: Duyệt danh sách các vai trò (roles) của người dùng và gán đồng thời vào 2 loại claim ('role' và ClaimTypes.Role) để tương thích hoàn hảo với cả Minimal APIs lẫn thư viện bảo mật mặc định của ASP.NET Core.",
            "Dòng 55: Thiết lập thời gian hết hạn nghiêm ngặt DateTime.UtcNow.AddMinutes(15) – giảm thiểu tối đa rủi ro nếu chẳng may Access Token bị rò rỉ trên đường truyền mạng.",
            "Dòng 61-67: Sử dụng RandomNumberGenerator.Create() (CSPRNG) để lấp đầy mảng 64 bytes ngẫu nhiên, sau đó chuyển sang Base64 string để làm Refresh Token. Thuật toán này có tính hỗn loạn cao (high entropy), triệt tiêu hoàn toàn nguy cơ bị tin tặc đoán mò chuỗi token."
        ],
        bg_color="EFF6FF",
        title_color=RGBColor(30, 64, 175)
    )

    # 3.2. RecipeAuthorizationHandler.cs
    add_heading_2(doc, "3.2. RecipeAuthorizationHandler.cs: Kiểm tra quyền Admin & chính chủ AuthorId (Chống BOLA)")
    add_para(
        doc,
        "Đoạn mã hiện thực cơ chế Resource-based Authorization của ASP.NET Core, đảm bảo các thao tác nhạy cảm trên thực thể Recipe (chỉnh sửa, xóa, xuất bản) chỉ được thực hiện bởi Admin hoặc tác giả sở hữu thực thể đó."
    )
    code_auth_handler = """public sealed class RecipeAuthorizationHandler
    : AuthorizationHandler<OperationAuthorizationRequirement, Recipe>
{
    protected override Task HandleRequirementAsync(
        AuthorizationHandlerContext context,
        OperationAuthorizationRequirement requirement,
        Recipe resource)
    {
        // 1. Nếu là Admin: Cấp toàn quyền trên mọi tài nguyên
        if (context.User.IsInRole("Admin"))
        {
            context.Succeed(requirement);
            return Task.CompletedTask;
        }

        // 2. Thao tác Read công khai cho tất cả mọi người
        if (requirement.Name == RecipeOperations.Read.Name)
        {
            context.Succeed(requirement);
            return Task.CompletedTask;
        }

        // 3. Trích xuất UserId từ JWT Claims (sub / NameIdentifier)
        var userId = context.User.FindFirst("sub")?.Value 
            ?? context.User.FindFirst(ClaimTypes.NameIdentifier)?.Value;

        // 4. So sánh trực tiếp với AuthorId của Recipe trong CSDL
        if (!string.IsNullOrEmpty(userId) &&
            string.Equals(resource.AuthorId, userId, StringComparison.OrdinalIgnoreCase))
        {
            context.Succeed(requirement); // Đúng chính chủ -> Cho phép
        }

        return Task.CompletedTask; // Không khớp -> Thất bại (HTTP 403 Forbidden)
    }
}"""
    add_code_block(doc, code_auth_handler, "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Authorization/RecipeAuthorizationHandler.cs (Dòng 22 - 52)")
    
    add_callout_box(
        doc,
        "🔍 GIẢI THÍCH CHI TIẾT TỪNG DÒNG CODE CHÍNH TRONG RECIPEAUTHORIZATIONHANDLER.CS:",
        [
            "Dòng 22-23: Kế thừa AuthorizationHandler với 2 tham số: OperationAuthorizationRequirement (loại thao tác: Create, Read, Update, Delete) và Recipe (đối tượng thực thể cụ thể đang bị tác động).",
            "Dòng 30-34: Kiểm tra context.User.IsInRole('Admin'). Nếu là quản trị viên hệ thống, gọi context.Succeed(requirement) để cho phép thực hiện ngay mọi thao tác mà không cần xét quyền sở hữu.",
            "Dòng 42-43: Trích xuất an toàn mã định danh người dùng đang gửi request từ token đã được giải mã trên server thông qua claim 'sub' hoặc ClaimTypes.NameIdentifier.",
            "Dòng 45-49: Kiểm tra nếu userId không rỗng và so sánh không phân biệt hoa thường string.Equals(resource.AuthorId, userId) với khóa ngoại AuthorId của bài viết. Nếu đúng là người tạo ra bài viết, gọi context.Succeed(requirement).",
            "Dòng 51: Nếu cả 2 điều kiện trên đều không thỏa mãn (ví dụ Đầu bếp A cố tình gửi request sửa bài của Đầu bếp B), hàm kết thúc mà không gọi context.Succeed(). Tầng bảo mật của ASP.NET Core sẽ tự động trả về HTTP 403 Forbidden, triệt tiêu 100% lỗ hổng BOLA / IDOR."
        ],
        bg_color="EFF6FF",
        title_color=RGBColor(30, 64, 175)
    )

    # 3.3. RecipeSearchExtensions.cs & RecipeConfiguration.cs
    add_heading_2(doc, "3.3. RecipeSearchExtensions.cs: GIN Index & SearchVector unaccent tiếng Việt")
    add_para(
        doc,
        "Đoạn mã cấu hình cột tính toán SearchVector trong Entity Framework Core kết hợp extension method WhereSearchMatches để thực hiện tìm kiếm toàn văn tiếng Việt không dấu với chỉ mục đảo GIN."
    )
    code_search = """// Cấu hình Cột SearchVector & Chỉ mục GIN trong RecipeConfiguration.cs:
builder.Property<NpgsqlTsVector>("SearchVector")
    .HasComputedColumnSql("to_tsvector('simple', unaccent(coalesce(\"Title\", '') || ' ' || coalesce(\"Description\", '')))", stored: true);
builder.HasIndex("SearchVector")
    .HasMethod("GIN");

// Extension method truy vấn tìm kiếm trong RecipeSearchExtensions.cs:
public static IQueryable<Recipe> WhereSearchMatches(this IQueryable<Recipe> query, string? keyword)
{
    if (string.IsNullOrWhiteSpace(keyword)) return query;

    var normalizedKeyword = keyword.Trim();
    // Tạo tsquery chuẩn hóa với cấu hình 'simple'
    var tsQuery = EF.Functions.WebSearchToTsQuery("simple", normalizedKeyword);

    // Khớp truy vấn với SearchVector qua chỉ mục GIN
    return query.Where(recipe =>
        EF.Property<NpgsqlTsVector>(recipe, "SearchVector").Matches(tsQuery));
}"""
    add_code_block(doc, code_search, "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/Extensions/RecipeSearchExtensions.cs (Dòng 10 - 45)")

    add_callout_box(
        doc,
        "🔍 GIẢI THÍCH CHI TIẾT TỪNG DÒNG CODE CHÍNH TRONG RECIPESEARCHEXTENSIONS.CS:",
        [
            "HasComputedColumnSql(..., stored: true): Tạo cột SearchVector dạng tsvector được tính toán và lưu vật lý (STORED) ngay trên ổ cứng mỗi khi bản ghi được INSERT hoặc UPDATE, giúp khi truy vấn không phải tốn CPU tính toán lại.",
            "unaccent(...): Hàm của extension PostgreSQL tự động bóc tách toàn bộ dấu thanh tiếng Việt (ví dụ: 'Phở bò Hà Nội' -> 'Pho bo Ha Noi').",
            "to_tsvector('simple', ...): Sử dụng bộ phân tích từ điển 'simple' để giữ nguyên toàn bộ các từ vựng tiếng Việt, ngăn ngừa việc áp dụng các quy tắc stemming tiếng Anh làm méo mó từ ngữ.",
            "HasMethod('GIN'): Thiết lập chỉ mục Generalized Inverted Index trên cột SearchVector, tạo cây mục lục đảo cho từng từ khóa.",
            "EF.Functions.WebSearchToTsQuery('simple', normalizedKeyword): Chuyển đổi chuỗi người dùng gõ trên thanh tìm kiếm thành cấu trúc tsquery tương tự cú pháp tìm kiếm của Google (hỗ trợ tìm cụm từ trong ngoặc kép, toán tử OR, AND).",
            "Matches(tsQuery): Ánh xạ thành toán tử @@ trong PostgreSQL, thực thi tìm kiếm chỉ trong vài mili-giây."
        ],
        bg_color="EFF6FF",
        title_color=RGBColor(30, 64, 175)
    )

    # 3.4. CulinaryBlogDbContext.cs
    add_heading_2(doc, "3.4. CulinaryBlogDbContext.cs: Cấu hình xmin làm ConcurrencyToken IsRowVersion()")
    add_para(
        doc,
        "Đoạn mã cấu hình cơ chế khóa lạc quan (Optimistic Concurrency Control) trong DbContext bằng cách tận dụng cột hệ thống xmin của PostgreSQL."
    )
    code_concurrency = """// Cấu hình trong CulinaryBlogDbContext.cs:
entity.Property(x => x.RowVersion)
    .IsRowVersion();

// Cấu hình AuditLogs & SearchVector kiểm toán:
var auditEntity = modelBuilder.Entity<AuditLog>();
auditEntity.ToTable("AuditLogs");
auditEntity.Property(x => x.Changes).HasColumnType("jsonb"); // Lưu Diff dạng JSONB"""
    add_code_block(doc, code_concurrency, "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/CulinaryBlogDbContext.cs (Dòng 290 - 305)")

    add_callout_box(
        doc,
        "🔍 GIẢI THÍCH CHI TIẾT TỪNG DÒNG CODE CHÍNH VỀ CONCURRENCY & AUDIT LOGS:",
        [
            "entity.Property(x => x.RowVersion).IsRowVersion(): Báo cho Npgsql và EF Core biết rằng thuộc tính RowVersion kiểu uint sẽ được ánh xạ với cột hệ thống xmin của PostgreSQL. Cột xmin này tự động tăng giá trị mỗi khi bản ghi bị thay đổi trong một transaction mới.",
            "Khi chạy lệnh UPDATE: EF Core tự động chèn WHERE Id = @id AND xmin = @originalXmin. Nếu bản ghi đã bị người khác sửa trước đó, lệnh UPDATE tác động 0 dòng, EF Core ném ngay DbUpdateConcurrencyException -> API trả về HTTP 409 Conflict.",
            "HasColumnType('jsonb'): Định dạng cột Changes lưu trữ cấu trúc dữ liệu JSON nhị phân (JSONB) của PostgreSQL, cho phép đánh chỉ mục và truy vấn cực nhanh các trường dữ liệu trước/sau khi thay đổi."
        ],
        bg_color="EFF6FF",
        title_color=RGBColor(30, 64, 175)
    )

    # 3.5. RateLimitingExtensions.cs
    add_heading_2(doc, "3.5. RateLimitingExtensions.cs: TokenBucketLimiter 200 req/min & FixedWindowLimiter")
    add_para(
        doc,
        "Đoạn mã thiết lập rào chắn bảo vệ API chống tấn công DoS, Brute-force và cạn kiệt tài nguyên máy chủ bằng 2 chính sách Rate Limiting riêng biệt."
    )
    code_ratelimit = """public static IServiceCollection AddAppRateLimiting(this IServiceCollection services)
{
    services.AddRateLimiter(options =>
    {
        // 1. Trả về mã lỗi HTTP 429 khi người dùng vượt quá ngưỡng cho phép
        options.RejectionStatusCode = StatusCodes.Status429TooManyRequests;

        // 2. Global Limiter cho toàn bộ API chung: Thuật toán Token Bucket (200 tokens/phút)
        options.GlobalLimiter = PartitionedRateLimiter.Create<HttpContext, string>(httpContext =>
        {
            var clientKey = GetClientKey(httpContext); // Lấy theo UserId hoặc IP máy khách
            return RateLimitPartition.GetTokenBucketLimiter(
                partitionKey: clientKey,
                factory: _ => new TokenBucketRateLimiterOptions
                {
                    TokenLimit = 200,
                    TokensPerPeriod = 200,
                    ReplenishmentPeriod = TimeSpan.FromMinutes(1),
                    AutoReplenishment = true
                });
        });

        // 3. Policy riêng cho API Đăng nhập nhạy cảm: Thuật toán Fixed Window (5 req/phút)
        options.AddFixedWindowLimiter("login-policy", opt =>
        {
            opt.PermitLimit = 5;
            opt.Window = TimeSpan.FromMinutes(1);
            opt.QueueLimit = 0; // Chặn ngay, không xếp hàng chờ
        });
    });
    return services;
}"""
    add_code_block(doc, code_ratelimit, "culinary-blog/src/backend/src/CulinaryBlog.API/Extensions/RateLimitingExtensions.cs (Dòng 19 - 65)")

    add_callout_box(
        doc,
        "🔍 GIẢI THÍCH CHI TIẾT TỪNG DÒNG CODE CHÍNH TRONG RATELIMITINGEXTENSIONS.CS:",
        [
            "Dòng 26: options.RejectionStatusCode = StatusCodes.Status429TooManyRequests chuẩn hóa mã phản hồi HTTP 429 Too Many Requests theo tiêu chuẩn RFC 6585.",
            "Dòng 33: GetClientKey(httpContext) ưu tiên lấy UserId nếu người dùng đã đăng nhập (JWT claim), nếu khách vãng lai thì lấy địa chỉ IP (hỗ trợ cả header X-Forwarded-For khi đứng sau Reverse Proxy).",
            "Dòng 35-46: Sử dụng thuật toán Token Bucket cho toàn bộ API với TokenLimit = 200 và cấp lại 200 tokens mỗi phút. Thuật toán này cho phép người dùng gửi các đợt request đột biến ngắn hạn (traffic bursts) nhưng vẫn duy trì lưu lượng trung bình ổn định.",
            "Dòng 50-55: Áp dụng 'login-policy' sử dụng thuật toán Fixed Window giới hạn nghiêm ngặt tối đa 5 lần thử đăng nhập/phút trên mỗi IP, QueueLimit = 0 chặn đứng hoàn toàn các cuộc tấn công Brute-force vét cạn mật khẩu và tấn công từ chối dịch vụ."
        ],
        bg_color="EFF6FF",
        title_color=RGBColor(30, 64, 175)
    )

    # 3.6. AuditLogInterceptor.cs
    add_heading_2(doc, "3.6. AuditLogInterceptor.cs: Bắt sự kiện SaveChanges, lọc nhạy cảm, lưu JSONB Diff")
    add_para(
        doc,
        "Đoạn mã can thiệp vào vòng đời lưu trữ của EF Core để tự động ghi nhận biến động dữ liệu trước và sau khi thay đổi (Diff) dạng JSONB mà không làm xáo trộn logic nghiệp vụ."
    )
    code_audit = """public sealed class AuditLogInterceptor(ICurrentUserService currentUserService) : SaveChangesInterceptor
{
    private static readonly HashSet<string> SensitivePropertyNames =
    [
        "Password", "PasswordHash", "Token", "TokenHash", "Secret", "SecurityStamp", "ConcurrencyStamp"
    ];

    public override ValueTask<InterceptionResult<int>> SavingChangesAsync(...)
    {
        AddAuditLogs(eventData.Context);
        return base.SavingChangesAsync(eventData, result, cancellationToken);
    }

    private void AddAuditLogs(DbContext? context)
    {
        if (context is null) return;
        context.ChangeTracker.DetectChanges();

        var changedEntries = context.ChangeTracker.Entries()
            .Where(entry => entry.State is EntityState.Added or EntityState.Modified or EntityState.Deleted)
            .ToList();

        foreach (var entry in changedEntries)
        {
            var auditLog = new AuditLog
            {
                Id = Guid.NewGuid(),
                EntityName = entry.Entity.GetType().Name,
                Action = entry.State.ToString(),
                UserId = currentUserService.UserId ?? "System",
                Timestamp = DateTimeOffset.UtcNow,
                Changes = GetChangesJson(entry) // Đóng gói JSONB Diff
            };
            context.Set<AuditLog>().Add(auditLog);
        }
    }
}"""
    add_code_block(doc, code_audit, "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/Interceptors/AuditLogInterceptor.cs (Dòng 13 - 75)")

    add_callout_box(
        doc,
        "🔍 GIẢI THÍCH CHI TIẾT TỪNG DÒNG CODE CHÍNH TRONG AUDITLOGINTERCEPTOR.CS:",
        [
            "Dòng 15-25: SensitivePropertyNames tạo danh sách đen (Blacklist) các thuộc tính nhạy cảm tuyệt đối không được ghi vào nhật ký kiểm toán (như mật khẩu băm, token bí mật) để đảm bảo tuân thủ tiêu chuẩn an toàn thông tin OWASP.",
            "Dòng 35-42: Ghi đè SavingChangesAsync() để việc lưu nhật ký kiểm toán và dữ liệu chính thức được thực hiện trong CÙNG MỘT TRANSACTION. Nếu lưu dữ liệu chính thành công thì AuditLog mới được commit, nếu lỗi thì cùng rollback.",
            "Dòng 53-57: Quét ChangeTracker để tìm ra tất cả các thực thể bị Added, Modified, Deleted.",
            "Dòng 69: Hàm GetChangesJson(entry) so sánh OriginalValues và CurrentValues của từng thuộc tính, chỉ ghi nhận những thuộc tính thực sự bị sửa đổi, đóng gói thành cấu trúc JSON dạng Diff lưu vào cột Changes kiểu jsonb của PostgreSQL."
        ],
        bg_color="EFF6FF",
        title_color=RGBColor(30, 64, 175)
    )

    # 3.7. QueryCacheBehavior.cs
    add_heading_2(doc, "3.7. QueryCacheBehavior.cs: Pipeline Behavior tự động nạp/đọc Redis Cache")
    add_para(
        doc,
        "Đoạn mã hiện thực mô hình Cache-Aside tự động trong MediatR Pipeline, giúp mọi truy vấn có khai báo ICacheableQuery đều được cache trên Redis 7 mà không cần viết lặp lại code trong từng Handler."
    )
    code_cache = """public sealed class QueryCacheBehavior<TRequest, TResponse>(
    ICacheService cacheService,
    IOptions<CacheOptions> cacheOptions,
    ILogger<QueryCacheBehavior<TRequest, TResponse>> logger)
    : IPipelineBehavior<TRequest, TResponse> where TRequest : notnull
{
    public async Task<TResponse> Handle(TRequest request, RequestHandlerDelegate<TResponse> next, CancellationToken ct)
    {
        // 1. Chỉ cache các request kế thừa ICacheableQuery
        if (request is not ICacheableQuery cacheableRequest)
            return await next();

        var cacheKey = cacheableRequest.CacheKey;

        // 2. Kiểm tra Redis Cache (Cache Hit)
        var cachedResponse = await cacheService.GetAsync<TResponse>(cacheKey, ct);
        if (cachedResponse is not null)
        {
            logger.LogInformation("Cache hit for key: {CacheKey}", cacheKey);
            return cachedResponse; // Trả về ngay trong 1ms
        }

        // 3. Cache Miss: Gọi handler chạy xuống PostgreSQL
        logger.LogInformation("Cache miss for key: {CacheKey}. Fetching from DB...", cacheKey);
        var response = await next();

        // 4. Lưu kết quả vào Redis với TTL
        if (response is not null)
        {
            var ttl = cacheableRequest.Expiration ?? TimeSpan.FromMinutes(15);
            await cacheService.SetAsync(cacheKey, response, ttl, ct);
        }

        return response;
    }
}"""
    add_code_block(doc, code_cache, "culinary-blog/src/backend/src/CulinaryBlog.Application/Behaviors/QueryCacheBehavior.cs (Dòng 17 - 65)")

    add_callout_box(
        doc,
        "🔍 GIẢI THÍCH CHI TIẾT TỪNG DÒNG CODE CHÍNH TRONG QUERYCACHEBEHAVIOR.CS:",
        [
            "Dòng 17-20: Cài đặt IPipelineBehavior<TRequest, TResponse> của MediatR, tạo một mắt xích trung gian chặn trước khi request tới Handler đích.",
            "Dòng 26-28: Kiểm tra nếu request implement interface ICacheableQuery thì mới xử lý cache, ngược lại gọi next() bỏ qua. Điều này giúp các lệnh Command hoặc các Query không muốn cache chạy bình thường.",
            "Dòng 32-37: Gọi cacheService.GetAsync<TResponse>(cacheKey). Nếu tìm thấy (Cache Hit), ghi log và lập tức return dữ liệu đã deserialize từ Redis mà không cho handler chạy tiếp, tiết kiệm 100% thời gian kết nối DB.",
            "Dòng 41: Khi Cache Miss, gọi await next() để handler chính thức truy vấn dữ liệu từ PostgreSQL.",
            "Dòng 44-48: Lấy kết quả từ DB, tự động lưu vào Redis qua cacheService.SetAsync kèm thời gian sống TTL (Time-To-Live, mặc định 15 phút hoặc theo cấu hình riêng của từng Query)."
        ],
        bg_color="EFF6FF",
        title_color=RGBColor(30, 64, 175)
    )



# ==============================================================================
# PHẦN 5: HƯỚNG DẪN NHÓM TRƯỞNG GIẢI THÍCH PHẦN VIỆC CỦA TỪNG THÀNH VIÊN
# ==============================================================================
def build_section_4_team_coordination(doc):
    add_heading_1(doc, "IV. HƯỚNG DẪN NHÓM TRƯỞNG GIẢI THÍCH PHẦN VIỆC CỦA TỪNG THÀNH VIÊN VỚI GIẢNG VIÊN")

    add_heading_2(doc, "4.1. Hướng dẫn phong thái Leader khi báo cáo phân công công việc")
    add_para(
        doc,
        "Khi giảng viên hỏi: 'Em là nhóm trưởng, hãy cho Thầy/Cô biết các bạn trong nhóm làm những gì và em phân chia công việc như thế nào?', "
        "đây là câu hỏi kiểm tra năng lực bao quát, tính khách quan và vai trò lãnh đạo của bạn. "
        "Một nhóm trưởng xuất sắc không chỉ nói bạn A làm frontend, bạn B làm backend chung chung, mà phải nói rõ: "
        "(1) Bạn đó phụ trách bài toán nghiệp vụ gì; "
        "(2) Bạn đó giải quyết bằng công nghệ/thư viện gì; "
        "(3) Đoạn code tiêu biểu nằm ở file nào trong repository; "
        "(4) Điểm nổi bật nhất mà bạn đó đã đóng góp cho dự án."
    )
    
    add_callout_box(
        doc,
        "💡 NGUYÊN TẮC 'VÀNG' KHI TRẢ LỜI VỀ CÁC THÀNH VIÊN KHÁC:",
        [
            "Tôn trọng và ghi nhận công sức của từng bạn, không ôm đồm vơ hết công lao về mình.",
            "Nắm vững vị trí code của cả 3 bạn để khi giảng viên hỏi xoáy vào bất kỳ bạn nào mà bạn đó bị bối rối/quên, Nhóm trưởng có thể đỡ lời ngay một cách mạch lạc.",
            "Nhấn mạnh vào tính phối hợp: Backend và Frontend đã thống nhất hợp đồng dữ liệu (API Contract qua DTO) như thế nào để tích hợp mượt mà."
        ],
        bg_color="FEF3C7",
        title_color=RGBColor(146, 64, 14)
    )

    # 4.2. Nguyễn Trung Hiếu
    add_heading_2(doc, "4.2. Thành viên Nguyễn Trung Hiếu (Backend Core Business & Media Lead)")
    add_bullet(doc, "Vai trò chính: ", "Phụ trách nghiệp vụ chi tiết của Công thức (Recipe Business Logic), Module Upload và Lưu trữ tệp đa phương tiện trên MinIO Object Storage, và Tính năng trải nghiệm Cooking Focus Mode.")
    add_bullet(doc, "Các chức năng chính đã cài đặt: ", 
               "(1) Nghiệp vụ vòng đời công thức: Tạo mới món ăn (CreateRecipe), Cập nhật thông tin (UpdateRecipe), Thay đổi trạng thái (Draft -> Published -> Archived -> Soft Deleted); "
               "(2) Quản lý tập hợp con: Thêm/sửa/xóa nguyên liệu nấu ăn (RecipeIngredients), các bước chế biến (RecipeSteps) và hẹn giờ từng bước; "
               "(3) Quản lý tính toán dinh dưỡng: Nhập và tính toán 6 chỉ số dinh dưỡng (NutritionInfo: Calories, Protein, Fat, Carbs, Fiber, Sodium); "
               "(4) Upload ảnh MinIO S3 an toàn: Kiểm tra định dạng, kích thước (<= 5MB) và đọc trực tiếp Magic Bytes của file ảnh trước khi lưu vào S3 Bucket.")
    
    add_para(doc, "Vị trí mã nguồn và các file code cốt lõi của Nguyễn Trung Hiếu:", bold_prefix="Tọa độ mã nguồn: ")
    add_bullet(doc, "• File nghiệp vụ tạo công thức: ", "culinary-blog/src/backend/src/CulinaryBlog.Application/Features/Recipes/Commands/CreateRecipe/CreateRecipeCommandHandler.cs (Xử lý lưu Recipe kèm Steps và Ingredients trong cùng 1 transaction).")
    add_bullet(doc, "• File kiểm tra Magic Bytes & Upload MinIO: ", "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Storage/MinioStorageService.cs (Hàm UploadAsync đọc byte đầu tiên để xác thực ảnh thật).")
    add_bullet(doc, "• File Minimal API Endpoints: ", "culinary-blog/src/backend/src/CulinaryBlog.API/Endpoints/RecipeEndpoints.cs (Định nghĩa các route GET, POST, PUT, DELETE cho công thức).")

    add_callout_box(
        doc,
        "⚠️ CÂU HỎI GIẢNG VIÊN HAY HỎI CHÉO BẠN HIẾU VÀ CÁCH NHÓM TRƯỞNG HỖ TRỢ TRẢ LỜI:",
        [
            "Hỏi: 'Khi người dùng upload ảnh, làm sao để chặn kẻ xấu đổi đuôi file .exe hay .php thành .jpg để tấn công server?'",
            "Cách trả lời: 'Dạ thưa Thầy/Cô, bạn Hiếu đã cài đặt cơ chế kiểm tra bảo mật 3 lớp trong MinioStorageService: Lớp 1 kiểm tra phần mở rộng (.jpg, .png); Lớp 2 kiểm tra MIME type từ HTTP request; và Lớp 3 (quan trọng nhất) là đọc trực tiếp các byte đầu tiên (Magic Bytes) của luồng file: Định dạng JPEG bắt buộc phải bắt đầu bằng [0xFF, 0xD8, 0xFF], định dạng PNG bắt đầu bằng [0x89, 0x50, 0x4E, 0x47]. Nếu không khớp magic bytes, hệ thống ném ngoại lệ InvalidImageException và từ chối tải lên MinIO ngay lập tức.'"
        ],
        bg_color="FDF2F8",
        title_color=RGBColor(157, 23, 77)
    )

    # 4.3. Nguyễn Đoàn Gia Huy
    add_heading_2(doc, "4.3. Thành viên Nguyễn Đoàn Gia Huy (Frontend Architecture Lead)")
    add_bullet(doc, "Vai trò chính: ", "Phụ trách toàn bộ kiến trúc Giao diện người dùng Next.js 16 App Router (React 19), Tích hợp phiên làm việc Auth.js v5 HttpOnly Cookie, Quản lý trạng thái đa tầng (TanStack Query v5 + Zustand) và Tối ưu Responsive.")
    add_bullet(doc, "Các chức năng chính đã cài đặt: ",
               "(1) Cấu trúc giao diện Next.js 16 App Router: Phân chia hợp lý giữa React Server Components (RSC cho Trang chủ, Chi tiết bài viết chuẩn SEO) và Client Components (cho các nút tương tác); "
               "(2) Quản lý phiên bảo mật với Auth.js v5: Lưu trữ JWT trong HttpOnly Cookie để chống rò rỉ qua mã độc XSS; "
               "(3) Quản lý Server State: Sử dụng TanStack Query v5 (React Query) để tự động cache dữ liệu công thức, tự động revalidate khi chuyển trang và giảm 80% số lượt gọi API dư thừa; "
               "(4) Quản lý Client State: Sử dụng Zustand (useAuthStore, useUIStore) để điều khiển đóng/mở thanh điều hướng, trạng thái Dark/Light Mode và giỏ nguyên liệu; "
               "(5) Giao diện Trang chủ (/) và Khám phá công thức (/recipes): Tích hợp bộ lọc đa tiêu chí (danh mục, độ khó, thời gian) và thanh tìm kiếm tự động đồng bộ lên URL Query String.")
    
    add_para(doc, "Vị trí mã nguồn và các file code cốt lõi của Nguyễn Đoàn Gia Huy:", bold_prefix="Tọa độ mã nguồn: ")
    add_bullet(doc, "• File Layout gốc và cấu hình Providers: ", "culinary-blog/src/frontend/src/app/layout.tsx (Cung cấp QueryClientProvider, SessionProvider và ThemeProvider).")
    add_bullet(doc, "• File cấu hình xác thực Auth.js: ", "culinary-blog/src/frontend/src/app/(auth)/login/page.tsx và proxy/middleware bảo vệ route riêng tư.")
    add_bullet(doc, "• File Zustand Stores: ", "culinary-blog/src/frontend/src/stores/useAuthStore.ts và useUIStore.ts.")
    add_bullet(doc, "• File Trang Khám phá công thức: ", "culinary-blog/src/frontend/src/app/(main)/recipes/page.tsx (Tích hợp bộ lọc và phân trang).")

    add_callout_box(
        doc,
        "⚠️ CÂU HỎI GIẢNG VIÊN HAY HỎI CHÉO BẠN HUY VÀ CÁCH NHÓM TRƯỞNG HỖ TRỢ TRẢ LỜI:",
        [
            "Hỏi: 'Tại sao em không lưu Token vào localStorage cho tiện gọi API từ JavaScript mà lại dùng HttpOnly Cookie qua Auth.js?'",
            "Cách trả lời: 'Dạ thưa Thầy/Cô, bạn Huy đã lựa chọn giải pháp HttpOnly Cookie vì đây là chuẩn an toàn cao nhất của OWASP. Nếu lưu token trong localStorage, bất kỳ đoạn script nào chạy trên trang (do thư viện bên thứ 3 hoặc tấn công XSS) đều có thể dùng window.localStorage.getItem() để đánh cắp token. Trong khi đó, trình duyệt cấm hoàn toàn JavaScript truy cập HttpOnly Cookie. Để chống CSRF, bạn Huy cấu hình cờ SameSite=Lax và Backend kiểm tra CORS nghiêm ngặt.'"
        ],
        bg_color="FDF2F8",
        title_color=RGBColor(157, 23, 77)
    )

    # 4.4. Phạm Minh Khải
    add_heading_2(doc, "4.4. Thành viên Phạm Minh Khải (Admin Dashboard & Form Lead)")
    add_bullet(doc, "Vai trò chính: ", "Phụ trách toàn bộ Bảng điều khiển Quản trị dành cho Admin (Admin Dashboard Panel), Quản trị Người dùng & Phân quyền, Quản trị Danh mục, Xem Nhật ký Hệ thống (Audit Logs), và Thiết kế Biểu mẫu Tạo công thức đa bước (Recipe Form Wizard).")
    add_bullet(doc, "Các chức năng chính đã cài đặt: ",
               "(1) Trang Quản trị Người dùng (/dashboard/users): Hiển thị danh sách người dùng, thay đổi vai trò (Admin, Author, User), và nút Khóa/Mở khóa tài khoản ngay lập tức (IsActive = false); "
               "(2) Trang Quản trị Danh mục (/dashboard/categories): Quản lý 12 chuyên mục ẩm thực, tải ảnh bìa danh mục lên MinIO và sắp xếp thứ tự hiển thị; "
               "(3) Trang Nhật ký Hệ thống (/dashboard/logs): Hiển thị danh sách kiểm toán, nhấp vào từng dòng để mở popup xem chi tiết JSONB Diff (so sánh chính xác giá trị cũ và mới của dữ liệu); "
               "(4) Form Tạo/Sửa công thức đa bước (/recipes/new): Sử dụng React Hook Form kết hợp thư viện kiểm tra Zod Schema để xác thực dữ liệu ngay tại trình duyệt trước khi gửi về Backend.")

    add_para(doc, "Vị trí mã nguồn và các file code cốt lõi của Phạm Minh Khải:", bold_prefix="Tọa độ mã nguồn: ")
    add_bullet(doc, "• File Quản trị Users: ", "culinary-blog/src/frontend/src/app/(dashboard)/dashboard/users/page.tsx (Giao diện bảng phân quyền và nút khóa tài khoản).")
    add_bullet(doc, "• File Quản trị Danh mục: ", "culinary-blog/src/frontend/src/app/(dashboard)/dashboard/categories/page.tsx (Thêm/sửa danh mục và upload ảnh).")
    add_bullet(doc, "• File Xem Nhật ký Audit Logs Diff: ", "culinary-blog/src/frontend/src/app/(dashboard)/dashboard/logs/page.tsx (Hiển thị JSONB Diff trực quan).")
    add_bullet(doc, "• File Form Tạo công thức đa bước: ", "culinary-blog/src/frontend/src/app/(dashboard)/recipes/new/CreateRecipeWizard.tsx (Quy trình 4 bước tạo món).")

    add_callout_box(
        doc,
        "⚠️ CÂU HỎI GIẢNG VIÊN HAY HỎI CHÉO BẠN KHẢI VÀ CÁCH NHÓM TRƯỞNG HỖ TRỢ TRẢ LỜI:",
        [
            "Hỏi: 'Khi Admin bấm nút Khóa tài khoản của một người dùng, hệ thống xử lý thế nào để người đó không thể thao tác tiếp?'",
            "Cách trả lời: 'Dạ thưa Thầy/Cô, trên giao diện của bạn Khải, nút Khóa gọi API PATCH /api/v1/users/{id}/lock. Ở Backend, hệ thống cập nhật User.IsActive = false, đồng thời gọi RefreshTokenRepository xóa sạch toàn bộ Refresh Tokens của user đó trong PostgreSQL. Khi Access Token 15 phút của user đó hết hạn, Client gửi refresh token lên sẽ bị từ chối ngay lập tức và bị đẩy văng ra trang Login.'"
        ],
        bg_color="FDF2F8",
        title_color=RGBColor(157, 23, 77)
    )

    # 4.5. Bảng ma trận phân công
    add_heading_2(doc, "4.5. Ma trận phân công công việc & Tọa độ mã nguồn chi tiết của 4 thành viên")
    add_para(
        doc,
        "Bảng tổng hợp chi tiết phân công trách nhiệm, công nghệ và vị trí file mã nguồn chính của toàn bộ 4 thành viên trong Nhóm 14:"
    )

    matrix_headers = ["Thành viên & Vai trò", "Module / Nghiệp vụ đảm nhận", "Công nghệ chính", "Vị trí File Mã nguồn Cốt lõi"]
    matrix_rows = [
        [
            "Nguyễn Nhất Minh\n(Nhóm trưởng - Backend Architecture Lead)",
            "• Kiến trúc Clean Architecture 4 tầng & CQRS\n• Thiết kế CSDL EF Core 10 & PostgreSQL 16\n• Full-Text Search GIN Index unaccent\n• Bảo mật JWT Rotation & Chống BOLA\n• Caching Redis 7 & Audit Log Interceptor\n• 71 Tests tự động trên Testcontainers",
            ".NET 10, EF Core 10, Npgsql GIN, MediatR, Redis 7, Testcontainers, Serilog",
            "• backend/src/CulinaryBlog.API/Program.cs\n• Infrastructure/Persistence/CulinaryBlogDbContext.cs\n• Infrastructure/Services/JwtService.cs\n• Infrastructure/Authorization/RecipeAuthorizationHandler.cs\n• Application/Behaviors/QueryCacheBehavior.cs\n• tests/CulinaryBlog.IntegrationTests/"
        ],
        [
            "Nguyễn Trung Hiếu\n(Backend Core Business & Media Lead)",
            "• Nghiệp vụ Vòng đời Công thức (CRUD Recipe)\n• Quản lý Bước nấu (Steps), Nguyên liệu\n• Tính toán 6 chỉ số Dinh dưỡng (Nutrition)\n• Upload ảnh MinIO S3 kiểm tra Magic Bytes\n• Tính năng Cooking Focus Mode & Timer",
            "MediatR Handlers, MinIO C# SDK, Web Audio API, FluentValidation",
            "• Application/Features/Recipes/Commands/CreateRecipeCommandHandler.cs\n• Infrastructure/Storage/MinioStorageService.cs\n• backend/src/CulinaryBlog.API/Endpoints/RecipeEndpoints.cs\n• frontend/src/features/recipes/components/CookingTimer.tsx"
        ],
        [
            "Nguyễn Đoàn Gia Huy\n(Frontend Architecture Lead)",
            "• Cấu trúc Next.js 16 App Router & Layout\n• Xác thực Auth.js v5 HttpOnly Cookie\n• Quản lý Server State: TanStack Query v5\n• Quản lý Client State: Zustand Stores\n• Trang chủ (/) và Khám phá món (/recipes)\n• Tối ưu Core Web Vitals & Responsive",
            "Next.js 16.3.5, React 19, TypeScript, TanStack Query v5, Zustand, Tailwind CSS",
            "• frontend/src/app/layout.tsx\n• frontend/src/app/(auth)/login/page.tsx\n• frontend/src/app/(main)/recipes/page.tsx\n• frontend/src/stores/useAuthStore.ts\n• frontend/src/stores/useUIStore.ts"
        ],
        [
            "Phạm Minh Khải\n(Admin Dashboard & Form Lead)",
            "• Trang Quản trị Users & Khóa tài khoản\n• Trang Quản trị Danh mục (12 categories)\n• Trang Xem Nhật ký Audit Logs Diff (JSONB)\n• Form Tạo/Sửa công thức đa bước (Wizard)\n• Kiểm tra dữ liệu Form với Zod Schema",
            "React Hook Form, Zod Schema, Radix UI, Lucide Icons, Tailwind CSS",
            "• frontend/src/app/(dashboard)/dashboard/users/page.tsx\n• frontend/src/app/(dashboard)/dashboard/categories/page.tsx\n• frontend/src/app/(dashboard)/dashboard/logs/page.tsx\n• frontend/src/app/(dashboard)/recipes/new/CreateRecipeWizard.tsx"
        ]
    ]

    add_custom_table(doc, matrix_headers, matrix_rows)



# ==============================================================================
# PHẦN 6: ĐỊNH HƯỚNG & CÁCH THỨC MỞ RỘNG DỰ ÁN TRONG TƯƠNG LAI
# ==============================================================================
def build_section_5_future_roadmap(doc):
    add_heading_1(doc, "V. ĐỊNH HƯỚNG & CÁCH THỨC MỞ RỘNG DỰ ÁN TRONG TƯƠNG LAI (EXTENSIBILITY ROADMAP)")
    add_para(
        doc,
        "Một trong những tiêu chí quan trọng nhất để đánh giá đồ án xuất sắc là khả năng mở rộng (Extensibility) và tầm nhìn kiến trúc của Nhóm trưởng. "
        "Dưới đây là 5 hướng mở rộng chiến lược đã được nhóm tính toán sẵn ngay từ khi thiết kế kiến trúc nền tảng, hoàn toàn dựa trên mã nguồn thực tế mà không đưa ra các lý thuyết viển vông:"
    )

    add_heading_2(doc, "5.1. Đồng bộ hóa lưu trữ Bình luận & Đánh giá sao xuống PostgreSQL")
    add_para(
        doc,
        "Hiện trạng: Giao diện Bình luận và Đánh giá 1–5 sao (CommentSection.tsx) đã hoạt động mượt mà ở phía Client (lưu trữ qua commentService.ts).\n"
        "Cách thức mở rộng chi tiết:\n"
        "• Bước 1: Trong tầng Domain và CSDL PostgreSQL, tạo 2 bảng RecipeComments và RecipeRatings.\n"
        "• Bảng RecipeComments: Sử dụng mô hình danh sách kề (Adjacency List) với cột ParentId trỏ về chính nó để hỗ trợ người dùng bình luận trả lời đa cấp (Nested Comments). Cột Content, Status (Pending, Approved), AuthorId.\n"
        "• Bảng RecipeRatings: Thiết lập ràng buộc duy nhất UniqueConstraint(RecipeId, UserId) để mỗi người dùng chỉ được vote 1 lần duy nhất, tránh việc spam vote điểm khống. Bảng Recipes thêm 2 cột tổng hợp AverageRating và TotalReviews được cập nhật tự động khi có đánh giá mới.\n"
        "• Bước 2: Viết các CQRS Command/Query Handlers trong tầng Application và bổ sung API endpoints POST /api/v1/recipes/{id}/comments, POST /api/v1/recipes/{id}/ratings trong RecipeEndpoints.cs."
    )

    add_heading_2(doc, "5.2. Mở rộng API Endpoints cho Favorites & Collections đồng bộ đa thiết bị")
    add_para(
        doc,
        "Hiện trạng: Trong CSDL PostgreSQL (CulinaryBlogDbContext.cs) và tầng Domain, nhóm đã thiết kế sẵn các thực thể RecipeFavorite, RecipeCollection và RecipeCollectionItem. Giao diện cũng đã có nút Bookmark lưu trên thẻ món ăn.\n"
        "Cách thức mở rộng chi tiết:\n"
        "• Xây dựng 2 nhóm Command Handlers: AddToFavoritesCommandHandler và AddToCollectionCommandHandler.\n"
        "• Mở 4 endpoints Minimal APIs mới:\n"
        "  - POST /api/v1/favorites/{recipeId}: Thêm vào danh sách yêu thích cá nhân.\n"
        "  - DELETE /api/v1/favorites/{recipeId}: Xóa khỏi danh sách yêu thích.\n"
        "  - POST /api/v1/collections: Tạo bộ sưu tập mới (ví dụ: 'Món ăn đãi tiệc cuối tuần').\n"
        "  - GET /api/v1/collections: Lấy danh sách bộ sưu tập của người dùng.\n"
        "• Dữ liệu yêu thích sẽ được lưu vĩnh viễn trên tài khoản người dùng, đồng bộ mượt mà giữa ứng dụng web trên máy tính và điện thoại di động."
    )

    add_heading_2(doc, "5.3. Tích hợp Background Worker gửi Email thực tế (RabbitMQ / Hangfire + SendGrid)")
    add_para(
        doc,
        "Hiện trạng: Luồng Quên mật khẩu (/forgot-password) đã hoàn thiện toàn bộ thuật toán sinh token HMAC-SHA256, kiểm tra thời hạn và chống dò quét tài khoản, nhưng hiện đang trả token trực tiếp ở môi trường Development để tiện kiểm thử.\n"
        "Cách thức mở rộng chi tiết:\n"
        "• Khi người dùng gửi yêu cầu Quên mật khẩu hoặc Đăng ký nhận tin ẩm thực (Newsletter), Handler không nên gọi SMTP gửi mail trực tiếp vì việc kết nối mạng tới máy chủ mail sẽ làm request bị nghẽn (mất 2–5 giây).\n"
        "• Giải pháp: Bắn một Domain Event (ví dụ ForgotPasswordRequestedEvent) vào hàng đợi tin nhắn (Message Broker như RabbitMQ hoặc thư viện Hangfire). Một tiến trình chạy ngầm độc lập (Background Worker Service) sẽ bốc message ra và gọi API của SendGrid hoặc Amazon SES để gửi email chứa đường link xác thực an toàn tới hòm thư người dùng."
    )

    add_heading_2(doc, "5.4. Image Processing Pipeline tự động cắt kích thước ảnh (ImageSharp)")
    add_para(
        doc,
        "Hiện trạng: Bảng RecipeImages trong CSDL đã thiết kế sẵn 3 cột Url: OriginalUrl, MediumUrl và ThumbnailUrl. Hệ thống hiện lưu ảnh gốc kiểm tra Magic Bytes lên MinIO S3 và tận dụng bộ tối ưu của Next.js <Image> (AVIF/WebP).\n"
        "Cách thức mở rộng chi tiết:\n"
        "• Khi ảnh gốc được tải lên MinIO S3, hệ thống kích hoạt một sự kiện ngầm trong Background Task.\n"
        "• Sử dụng thư viện SixLabors.ImageSharp để tự động cắt ảnh gốc thành 2 phiên bản tối ưu:\n"
        "  - ThumbnailUrl (kích thước 400x300, nén WebP): Dành cho thẻ món ăn hiển thị ở Trang chủ và Danh mục.\n"
        "  - MediumUrl (kích thước 800x600, nén WebP): Dành cho phần hình ảnh minh họa của các bước nấu trong trang chi tiết.\n"
        "• Nhờ đó, băng thông truyền tải hình ảnh trên di động sẽ giảm hơn 70%, nâng điểm Google PageSpeed Insights lên mức tối đa."
    )

    add_heading_2(doc, "5.5. Lộ trình nâng cấp từ Modular Monolith sang Microservices khi chịu tải lớn")
    add_para(
        doc,
        "Hiện trạng: Hệ thống hiện tại đang vận hành dưới dạng Modular Monolith theo chuẩn Clean Architecture 4 tầng phân tách nghiêm ngặt.\n"
        "Cách thức chuyển đổi sang Microservices khi đạt hàng triệu lượt truy cập:\n"
        "• Nhờ sử dụng MediatR CQRS, ranh giới giữa các module trong Solution hoàn toàn độc lập.\n"
        "• Khi cần scale riêng lẻ, ta có thể dễ dàng bóc tách thành 3 dịch vụ Microservices độc lập:\n"
        "  1. Identity Service: Quản lý đăng ký, đăng nhập, cấp phát JWT, xác thực OAuth2.\n"
        "  2. Recipe Catalog Service: Quản lý công thức, danh mục, Full-Text Search và Caching Redis.\n"
        "  3. Media & Asset Service: Quản lý upload ảnh, MinIO S3 và xử lý cắt ảnh tự động.\n"
        "• Đặt một API Gateway (như YARP - Yet Another Reverse Proxy hoặc Ocelot) ở phía trước để điều phối luồng request, và sử dụng gRPC để các dịch vụ nội bộ giao tiếp với nhau với độ trễ cực thấp."
    )

# ==============================================================================
# PHẦN 7: BỘ KỊCH BẢN VẤN ĐÁP THỦ KHOA CHO NHÓM TRƯỞNG TRƯỚC HỘI ĐỒNG
# ==============================================================================
def build_section_6_exam_scenarios(doc):
    add_heading_1(doc, "VI. BỘ KỊCH BẢN VẤN ĐÁP 'THỦ KHOA' CHO NHÓM TRƯỞNG TRƯỚC HỘI ĐỒNG (10 CÂU HỎI HÓC BÚA)")
    add_para(
        doc,
        "Dưới đây là 10 câu hỏi tình huống chuyên sâu mà các giảng viên phản biện giàu kinh nghiệm thường sử dụng để 'thử lửa' năng lực thật sự của Nhóm trưởng. "
        "Mỗi câu hỏi đều được biên soạn câu trả lời mẫu ngắn gọn, tự tin và trúng trọng tâm kỹ thuật:"
    )

    scenarios = [
        ("Câu 1: Em kiểm soát chất lượng mã nguồn và sự xung đột khi các thành viên nộp code (Merge Code) như thế nào?",
         "Trả lời: 'Dạ thưa Thầy/Cô, em thiết lập quy trình Git Flow nghiêm ngặt: Nhánh main được bảo vệ (Branch Protection), không thành viên nào được phép push trực tiếp vào main. "
         "Mỗi bạn tạo branch riêng theo tính năng (feature branch), khi xong việc phải tạo Pull Request (PR). Em là người trực tiếp review code, chạy kiểm thử tự động (dotnet test) để đảm bảo 100% 71 bài test đều Passed và chạy npx tsc --noEmit kiểm tra lỗi TypeScript Frontend thì mới cho phép merge vào nhánh chính.'"),

        ("Câu 2: Nếu hệ thống bị tấn công DoS hoặc kẻ xấu dùng tool gửi 10.000 request đăng nhập mỗi giây, em chống đỡ bằng cách nào?",
         "Trả lời: 'Dạ, em đã xây dựng 2 tầng phòng vệ: (1) Ở tầng API Backend, em áp dụng Rate Limiting trong RateLimitingExtensions.cs với login-policy theo thuật toán Fixed Window chỉ cho phép tối đa 5 request/phút trên mỗi IP. Vượt ngưỡng sẽ bị trả về ngay HTTP 429 Too Many Requests mà không tốn tài nguyên truy vấn DB. (2) Mật khẩu được băm bằng PasswordHasher với thuật toán HMAC-SHA256 có muối (salt), thời gian kiểm tra được thiết kế kháng tấn công Timing Attack.'"),

        ("Câu 3: Tại sao trong Clean Architecture, Application không được dùng trực tiếp DbContext của EF Core mà phải qua Repository?",
         "Trả lời: 'Dạ, theo Dependency Rule, Application chứa quy tắc nghiệp vụ cốt lõi, không được dính chặt vào công nghệ hạ tầng. Nếu gọi trực tiếp DbContext, khi em muốn Unit Test cho Handler, em bắt buộc phải dựng DbContext giả lập rất cồng kềnh. Dùng IRecipeRepository giúp em dễ dàng Mock bằng Moq/NSubstitute chỉ trong 1 dòng code, đồng thời gom toàn bộ các câu query phức tạp như SearchVector unaccent vào 1 nơi duy nhất.'"),

        ("Câu 4: Dự án của em có bao nhiêu bảng trong CSDL và quan hệ giữa chúng ra sao?",
         "Trả lời: 'Dạ, CSDL có 9 bảng chính: AspNetUsers (Người dùng) quan hệ 1-N với Recipes (AuthorId); Categories (Chuyên mục) quan hệ 1-N với Recipes (CategoryId); Recipes quan hệ 1-N với RecipeIngredients (Nguyên liệu), RecipeSteps (Các bước nấu) và RecipeImages (Bộ sưu tập ảnh). Bảng RefreshTokens lưu phiên xác thực, và bảng AuditLogs (kiểu JSONB) lưu lịch sử kiểm toán độc lập.'"),

        ("Câu 5: Khi nào thì em nên dùng .AsSplitQuery() và khi nào KHÔNG NÊN dùng?",
         "Trả lời: 'Dạ, NÊN dùng khi thực thể cha Include từ 2 collection con 1-N trở lên (như Recipe có Ingredients, Steps, Images) để triệt tiêu Cartesian Explosion. KHÔNG NÊN dùng khi câu query chỉ Include các bảng quan hệ 1-1 hoặc N-1 (như Recipe.Category), hoặc khi ứng dụng đòi hỏi tính nhất quán tức thì tuyệt đối (Strict Snapshot Consistency) vì split query tách thành nhiều câu SQL con có thể chịu rủi ro dữ liệu con bị sửa đổi giữa các lần thực thi.'"),

        ("Câu 6: Tại sao em lại cấu hình PostgreSQL unaccent với từ điển 'simple' mà không dùng từ điển 'english'?",
         "Trả lời: 'Dạ, vì từ điển 'english' sẽ tự động áp dụng các quy tắc biến đổi từ (Stemming) của tiếng Anh (ví dụ cắt bỏ đuôi s, ed, ing). Trong khi từ vựng tiếng Việt sau khi bóc tách dấu thanh (như 'thit', 'kho', 'banh') là các từ hoàn chỉnh. Sử dụng từ điển 'simple' sẽ giữ nguyên 100% hình thái của từ tiếng Việt sau khi unaccent, giúp việc so khớp từ khóa chính xác tuyệt đối.'"),

        ("Câu 7: Cơ chế Token Rotation có rủi ro gì khi người dùng mở nhiều tab trình duyệt cùng lúc không? Cách xử lý?",
         "Trả lời: 'Dạ, có rủi ro là Tab A gửi Refresh Token đi xoay vòng, trong khi Tab B cũng gửi đúng token đó đi dẫn đến bị hệ thống hiểu lầm là Token Theft. Để xử lý triệt để, ở Frontend bạn Huy đã cài đặt cơ chế khóa yêu cầu (Request Deduplication / Mutex Lock) qua Axios/Fetch Interceptor: Khi có 1 tab đang refresh, các tab khác sẽ tạm dừng và chờ kết quả token mới để cùng sử dụng, không gửi nhiều request refresh đồng thời.'"),

        ("Câu 8: Làm sao em chứng minh được 71 bài test tự động của nhóm chạy trên CSDL thật mà không phải test giả lập?",
         "Trả lời: 'Dạ, em có thể chạy trực tiếp lệnh dotnet test ngay tại đây cho Thầy/Cô xem. Trong project CulinaryBlog.IntegrationTests, em sử dụng thư viện Testcontainers. Khi lệnh test chạy, Docker trên máy sẽ tự động khởi động một container PostgreSQL thật. Các bài test gửi request HTTP thật vào WebApplicationFactory, truy vấn qua GIN Index và kiểm tra mã HTTP Status Code trả về thật.'"),

        ("Câu 9: Sự cố kỹ thuật lớn nhất mà nhóm gặp phải trong quá trình làm đồ án là gì và em đã giải quyết ra sao?",
         "Trả lời: 'Dạ, sự cố lớn nhất là khi kết hợp tìm kiếm tiếng Việt và phân trang Keyset. Ban đầu dùng LIKE thì tìm kiếm rất chậm và bị nhảy trang (Data Drift) khi có bài mới thêm vào. Em đã trực tiếp nghiên cứu tài liệu PostgreSQL, cài đặt extension unaccent, xây dựng chỉ mục GIN trên cột tính toán SearchVector và chuyển thuật toán phân trang sang Keyset Pagination (so sánh CreatedAt/Id). Tốc độ tìm kiếm đã tăng từ 800ms xuống dưới 10ms.'"),

        ("Câu 10: Nếu được cho thêm 1 tháng để hoàn thiện dự án, em sẽ ưu tiên nâng cấp điều gì đầu tiên?",
         "Trả lời: 'Dạ, em sẽ ưu tiên nâng cấp 2 việc: (1) Kết nối Message Queue (RabbitMQ) để đẩy việc gửi email và cắt ảnh tự động sang Background Worker chạy ngầm, giúp thời gian phản hồi của API tạo bài viết giảm xuống dưới 50ms; và (2) Viết thêm các test E2E (End-to-End) bằng Playwright để tự động hóa toàn bộ việc kiểm tra luồng trải nghiệm người dùng từ Frontend Next.js xuống Backend.'")
    ]

    for title, ans in scenarios:
        p_q = doc.add_paragraph()
        p_q.paragraph_format.space_before = Pt(8)
        p_q.paragraph_format.space_after = Pt(2)
        p_q.paragraph_format.keep_with_next = True
        r_q = p_q.add_run(title)
        r_q.font.name = 'Times New Roman'
        r_q.font.size = Pt(12)
        r_q.font.bold = True
        r_q.font.color.rgb = RGBColor(146, 64, 14)

        p_a = doc.add_paragraph()
        p_a.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_a.paragraph_format.space_after = Pt(6)
        p_a.paragraph_format.line_spacing = 1.2
        r_a = p_a.add_run(ans)
        r_a.font.name = 'Times New Roman'
        r_a.font.size = Pt(11.5)
        r_a.font.color.rgb = RGBColor(31, 41, 55)

    doc.add_page_break()


# ==============================================================================
# HÀM MAIN THỰC THI & LƯU FILE
# ==============================================================================
if __name__ == "__main__":
    doc = create_document()
    build_cover_and_toc(doc)
    build_section_1_overview(doc)
    build_section_2_mechanisms(doc)
    build_section_3_code_evidence(doc)
    build_section_4_team_coordination(doc)
    build_section_5_future_roadmap(doc)
    build_section_6_exam_scenarios(doc)

    output_paths = [
        r"D:\PTUDWEBNC_Nhom14\BAO_CAO_NHIEM_VU_NHOM_TRUONG_NGUYEN_NHAT_MINH.docx",
        r"C:\Users\admin\.gemini\antigravity\brain\9b9cdd9e-8704-4d25-b492-42f59b703114\BAO_CAO_NHIEM_VU_NHOM_TRUONG_NGUYEN_NHAT_MINH.docx"
    ]

    for p in output_paths:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        doc.save(p)
        print(f"Successfully generated: {p}")
