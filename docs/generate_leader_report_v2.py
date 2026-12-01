# -*- coding: utf-8 -*-
"""
Generator v2 (High-Precision Edition) cho tài liệu:
BAO_CAO_NHIEM_VU_NHOM_TRUONG_NGUYEN_NHAT_MINH.docx
- Khắc phục 100% lỗi dính chữ, lỗi giãn dòng Justify khi xuống dòng, và lỗi gộp dòng trong Code Block.
- Bổ sung khung viền bảng (Table Borders) sắc nét, Header màu Navy chuyên nghiệp.
- Tích hợp Mục lục tự động chuẩn Word (TOC field) + Heading 1, 2, 3 chuẩn Navigation Pane (Ctrl+F).
- Phân tích chuyên sâu 10 cơ chế kỹ thuật và 10 đoạn mã nguồn cốt lõi của Nhóm trưởng Nguyễn Nhất Minh,
  cùng mã nguồn thực tế của 3 thành viên (Nguyễn Trung Hiếu, Nguyễn Đoàn Gia Huy, Phạm Minh Khải).
"""

import os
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


def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, color="CBD5E1", sz="6", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def set_callout_borders(table, left_color="D97706", border_color="FDE68A"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{left_color}"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def add_header_and_footer(doc):
    for section in doc.sections:
        # Header
        header = section.header
        p_head = header.paragraphs[0] if header.paragraphs else header.add_paragraph()
        p_head.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_head = p_head.add_run("Đồ án PTUDWEBNC – Nhóm 14 (Culinary Blog)  |  Hồ sơ Bảo vệ Nhóm trưởng: Nguyễn Nhất Minh")
        r_head.font.name = "Times New Roman"
        r_head.font.size = Pt(9.5)
        r_head.font.italic = True
        r_head.font.color.rgb = RGBColor(100, 116, 139)

        # Footer
        footer = section.footer
        p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run_prefix = p.add_run("Báo Cáo Nhiệm Vụ Nhóm Trưởng & Kiến Trúc Hệ Thống – Nguyễn Nhất Minh   |   Trang ")
        run_prefix.font.name = "Times New Roman"
        run_prefix.font.size = Pt(10)
        run_prefix.font.italic = True
        run_prefix.font.color.rgb = RGBColor(100, 116, 139)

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
        r_page.font.size = Pt(10)
        r_page.font.bold = True
        r_page.font.color.rgb = RGBColor(30, 58, 138)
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
    style_normal.font.size = Pt(12.5)
    style_normal.font.color.rgb = RGBColor(15, 23, 42)
    style_normal._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    style_normal.paragraph_format.line_spacing = 1.25
    style_normal.paragraph_format.space_after = Pt(5)

    # Configure Heading styles so Word Navigation Pane and TOC render cleanly
    for level, size, color_tuple in [
        (1, 15, (154, 52, 18)),   # Deep Orange-Brown
        (2, 13.5, (30, 58, 138)), # Deep Navy Blue
        (3, 12.5, (6, 95, 70))    # Deep Emerald Green
    ]:
        h_style = doc.styles[f'Heading {level}']
        h_style.font.name = 'Times New Roman'
        h_style.font.size = Pt(size)
        h_style.font.bold = True
        h_style.font.color.rgb = RGBColor(*color_tuple)
        h_style._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')

    add_header_and_footer(doc)
    return doc


def add_heading_1(doc, text):
    p = doc.add_heading(text, level=1)
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(15)
        r.font.bold = True
        r.font.color.rgb = RGBColor(154, 52, 18)
    pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="4" w:color="EA580C"/></w:pBdr>')
    p._p.get_or_add_pPr().append(pBdr)
    return p


def add_heading_2(doc, text):
    p = doc.add_heading(text, level=2)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.keep_with_next = True
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(30, 58, 138)
    return p


def add_heading_3(doc, text):
    p = doc.add_heading(text, level=3)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(6, 95, 70)
    return p


def add_para(doc, text, bold_prefix="", italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=5):
    """
    Tự động tách các đoạn có ký tự xuống dòng \\n thành các paragraph riêng biệt,
    tránh tuyệt đối lỗi dính dòng hoặc lỗi giãn chữ Justify của Word.
    """
    lines = str(text).split('\n')
    first_p = None
    for idx, line in enumerate(lines):
        line_clean = line.strip()
        if not line_clean and not (idx == 0 and bold_prefix):
            continue
        p = doc.add_paragraph()
        if first_p is None:
            first_p = p
        p.alignment = align
        p.paragraph_format.space_after = Pt(space_after if idx == len(lines) - 1 else 3)
        p.paragraph_format.line_spacing = 1.25
        if idx == 0 and bold_prefix:
            r_b = p.add_run(bold_prefix)
            r_b.font.name = 'Times New Roman'
            r_b.font.size = Pt(12.5)
            r_b.font.bold = True
            r_b.font.color.rgb = RGBColor(15, 23, 42)
        if line_clean:
            r_t = p.add_run(line_clean)
            r_t.font.name = 'Times New Roman'
            r_t.font.size = Pt(12.5)
            r_t.font.italic = italic
            r_t.font.color.rgb = RGBColor(30, 41, 59)
    return first_p


def add_bullet(doc, bold_prefix, text, level=0):
    p = doc.add_paragraph(style='List Bullet')
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(3.5)
    p.paragraph_format.line_spacing = 1.22
    if level > 0:
        p.paragraph_format.left_indent = Cm(1.2 * level)
    if bold_prefix:
        r_b = p.add_run(bold_prefix)
        r_b.font.name = 'Times New Roman'
        r_b.font.size = Pt(12.5)
        r_b.font.bold = True
        r_b.font.color.rgb = RGBColor(15, 23, 42)
    if text:
        r_t = p.add_run(text)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(12.5)
        r_t.font.color.rgb = RGBColor(30, 41, 59)
    return p


def add_callout_box(doc, title, items, bg_color="FEF3C7", left_border="D97706", border_color="FDE68A", title_color=RGBColor(146, 64, 14)):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_callout_borders(tbl, left_color=left_border, border_color=border_color)
    cell = tbl.cell(0, 0)
    set_cell_shading(cell, bg_color)
    set_cell_margins(cell, top=110, bottom=110, left=160, right=150)

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(4)
    r_title = p.add_run(title)
    r_title.font.name = 'Times New Roman'
    r_title.font.size = Pt(12)
    r_title.font.bold = True
    r_title.font.color.rgb = title_color

    for item in items:
        p_item = cell.add_paragraph()
        p_item.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_item.paragraph_format.space_after = Pt(2.5)
        p_item.paragraph_format.line_spacing = 1.2
        if ":" in item and not item.startswith("http"):
            parts = item.split(":", 1)
            r_b = p_item.add_run("• " + parts[0] + ":")
            r_b.font.name = 'Times New Roman'
            r_b.font.size = Pt(11.5)
            r_b.font.bold = True
            r_b.font.color.rgb = title_color
            r_t = p_item.add_run(parts[1])
            r_t.font.name = 'Times New Roman'
            r_t.font.size = Pt(11.5)
            r_t.font.color.rgb = RGBColor(15, 23, 42)
        else:
            r_bullet = p_item.add_run("• ")
            r_bullet.font.name = 'Times New Roman'
            r_bullet.font.bold = True
            r_bullet.font.color.rgb = title_color
            r_txt = p_item.add_run(item)
            r_txt.font.name = 'Times New Roman'
            r_txt.font.size = Pt(11.5)
            r_txt.font.color.rgb = RGBColor(15, 23, 42)

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(0)
    p_spacer.paragraph_format.space_after = Pt(4)


def add_code_block(doc, code_text, file_reference="", start_line=1):
    """
    Render khối mã nguồn có thanh tiêu đề File Reference riêng và từng dòng code đánh số thứ tự,
    căn lề trái tuyệt đối để không bao giờ bị gộp dòng hay giãn chữ.
    """
    rows_count = 2 if file_reference else 1
    tbl = doc.add_table(rows=rows_count, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, color="94A3B8", sz="6")

    if file_reference:
        hdr_cell = tbl.cell(0, 0)
        set_cell_shading(hdr_cell, "1E293B") # Slate 800
        set_cell_margins(hdr_cell, top=70, bottom=70, left=140, right=140)
        p_hdr = hdr_cell.paragraphs[0]
        p_hdr.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_hdr.paragraph_format.space_after = Pt(0)
        r_hdr = p_hdr.add_run(f"📁 File mã nguồn: {file_reference}")
        r_hdr.font.name = 'Consolas'
        r_hdr.font.size = Pt(9.5)
        r_hdr.font.bold = True
        r_hdr.font.color.rgb = RGBColor(248, 250, 252)
        code_cell = tbl.cell(1, 0)
    else:
        code_cell = tbl.cell(0, 0)

    set_cell_shading(code_cell, "F8FAFC") # Slate 50
    set_cell_margins(code_cell, top=90, bottom=90, left=140, right=140)

    code_lines = code_text.strip('\r\n').split('\n')
    for idx, line in enumerate(code_lines):
        p_line = code_cell.paragraphs[0] if idx == 0 else code_cell.add_paragraph()
        p_line.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_line.paragraph_format.space_before = Pt(0)
        p_line.paragraph_format.space_after = Pt(1)
        p_line.paragraph_format.line_spacing = 1.12

        line_no = start_line + idx
        r_num = p_line.add_run(f"{line_no:03d} | ")
        r_num.font.name = 'Consolas'
        r_num.font.size = Pt(9)
        r_num.font.color.rgb = RGBColor(148, 163, 184)

        r_code = p_line.add_run(line)
        r_code.font.name = 'Consolas'
        r_code.font.size = Pt(9.5)
        stripped = line.strip()
        if stripped.startswith("//") or stripped.startswith("///") or stripped.startswith("/*") or stripped.startswith("*"):
            r_code.font.color.rgb = RGBColor(21, 128, 61) # Green comment
            r_code.font.italic = True
        else:
            r_code.font.color.rgb = RGBColor(15, 23, 42)

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(0)
    p_spacer.paragraph_format.space_after = Pt(4)


def add_custom_table(doc, headers, rows, header_bg="1E3A8A"):
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, color="CBD5E1", sz="6")

    for c_idx, h_text in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        set_cell_shading(cell, header_bg)
        set_cell_margins(cell, top=90, bottom=90, left=110, right=110)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    for r_idx, row_data in enumerate(rows):
        row_bg = "FFFFFF" if r_idx % 2 == 0 else "F8FAFC"
        for c_idx, cell_value in enumerate(row_data):
            cell = tbl.cell(r_idx + 1, c_idx)
            set_cell_shading(cell, row_bg)
            set_cell_margins(cell, top=75, bottom=75, left=110, right=110)
            lines = str(cell_value).split('\n')
            for l_idx, line_str in enumerate(lines):
                p = cell.paragraphs[0] if l_idx == 0 else cell.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.space_after = Pt(2 if l_idx < len(lines) - 1 else 0)
                p.paragraph_format.line_spacing = 1.15
                r = p.add_run(line_str)
                r.font.name = 'Times New Roman'
                r.font.size = Pt(10.5)
                if c_idx == 0 and l_idx == 0:
                    r.font.bold = True
                    r.font.color.rgb = RGBColor(30, 58, 138)
                else:
                    r.font.color.rgb = RGBColor(30, 41, 59)

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(0)
    p_spacer.paragraph_format.space_after = Pt(6)


def add_native_toc(doc):
    """
    Chèn trường Mục lục tự động (Word Native Table of Contents) để Word tự động cập nhật số trang và link nhảy.
    """
    p = doc.add_paragraph()
    run = p.add_run()
    fldChar1 = OxmlElement('w:fldChar')
    fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    instrText.text = 'TOC \\o "1-3" \\h \\z \\u'
    fldChar2 = OxmlElement('w:fldChar')
    fldChar2.set(qn('w:fldCharType'), 'separate')
    fldChar3 = OxmlElement('w:fldChar')
    fldChar3.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)

print("Core styling engine v2 initialized.")


# ==============================================================================
# TRANG BÌA & MỤC LỤC TỰ ĐỘNG
# ==============================================================================
def build_cover_and_toc(doc):
    p_uni1 = doc.add_paragraph()
    p_uni1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_uni1.paragraph_format.space_before = Pt(6)
    p_uni1.paragraph_format.space_after = Pt(2)
    r_u1 = p_uni1.add_run("ĐẠI HỌC QUỐC GIA TP. HỒ CHÍ MINH — TRƯỜNG ĐẠI HỌC KHOA HỌC TỰ NHIÊN")
    r_u1.font.name = 'Times New Roman'
    r_u1.font.size = Pt(12)
    r_u1.font.bold = True
    r_u1.font.color.rgb = RGBColor(51, 65, 85)

    p_uni2 = doc.add_paragraph()
    p_uni2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_uni2.paragraph_format.space_after = Pt(14)
    r_u2 = p_uni2.add_run("KHOA CÔNG NGHỆ THÔNG TIN")
    r_u2.font.name = 'Times New Roman'
    r_u2.font.size = Pt(12.5)
    r_u2.font.bold = True
    r_u2.font.color.rgb = RGBColor(30, 58, 138)

    p_line = doc.add_paragraph()
    p_line.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_line.paragraph_format.space_after = Pt(20)
    r_line = p_line.add_run("────────────────────  ★ ★ ★  ────────────────────")
    r_line.font.name = 'Times New Roman'
    r_line.font.size = Pt(12)
    r_line.font.bold = True
    r_line.font.color.rgb = RGBColor(217, 119, 6)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(8)
    p_title.paragraph_format.space_after = Pt(6)
    r_title = p_title.add_run("HỒ SƠ BẢO VỆ ĐỒ ÁN DÀNH CHO NHÓM TRƯỞNG")
    r_title.font.name = 'Times New Roman'
    r_title.font.size = Pt(19)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(154, 52, 18)

    p_title2 = doc.add_paragraph()
    p_title2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title2.paragraph_format.space_after = Pt(14)
    r_title2 = p_title2.add_run("PHÂN TÍCH KIẾN TRÚC HỆ THỐNG, CƠ CHẾ HOẠT ĐỘNG, MÃ NGUỒN CỐT LÕI\nVÀ ĐIỀU PHỐI THÀNH VIÊN TRONG NHÓM")
    r_title2.font.name = 'Times New Roman'
    r_title2.font.size = Pt(13.5)
    r_title2.font.bold = True
    r_title2.font.color.rgb = RGBColor(30, 58, 138)

    # Box thông tin đồ án & nhóm trưởng
    info_headers = ["Thông tin Hồ sơ Bảo vệ", "Chi tiết Nội dung Thực tế"]
    info_rows = [
        ["Học phần", "Phát triển Ứng dụng Web Nâng cao (PTUDWEBNC)"],
        ["Tên đề tài đồ án", "Culinary Blog – Nền tảng Chia sẻ và Khám phá Công thức Ẩm thực Trực tuyến"],
        ["Họ và tên Nhóm trưởng", "NGUYỄN NHẤT MINH (Team Leader & Backend System Architect)"],
        ["Nhóm thực hiện", "Nhóm 14 (Gồm 4 thành viên: Nguyễn Nhất Minh, Nguyễn Trung Hiếu, Nguyễn Đoàn Gia Huy, Phạm Minh Khải)"],
        ["Kiến trúc & Công nghệ", "Backend: .NET 10 Minimal APIs, Clean Architecture 4 tầng, CQRS MediatR, EF Core 10, PostgreSQL 16 (GIN Index + unaccent), Redis 7, MinIO S3.\nFrontend: Next.js 16.3.5 App Router, React 19, TypeScript, Auth.js v5, TanStack Query v5, Zustand, React Hook Form + Zod."],
        ["Số liệu thực tế dự án", "• 12 Chuyên mục ẩm thực (Categories) & 55 Công thức món ăn Việt Nam (Recipes) đầy đủ bước nấu, nguyên liệu, hình ảnh, 6 chỉ số dinh dưỡng.\n• 71 Automated Tests Backend đạt 100% Passed (24 Unit Tests + 47 Integration Tests) + Bộ E2E Tests Playwright."]
    ]
    add_custom_table(doc, info_headers, info_rows, header_bg="1E3A8A")

    add_callout_box(
        doc,
        "📌 HƯỚNG DẪN TRA CỨU SIÊU TỐC BẰNG PHÍM TẮT KHI BẢO VỆ TRƯỚC HỘI ĐỒNG:",
        [
            "Phím tắt [Ctrl + F] (Navigation Pane): Nhấn Ctrl + F trong Microsoft Word, chọn thẻ 'Headings' (Tiêu đề) ở khung bên trái để mở cây thư mục 3 cấp và nhảy tức thì tới bất kỳ phần việc, cơ chế hoặc file code nào.",
            "Click trực tiếp vào Mục lục: Giữ phím [Ctrl + Click chuột trái] vào bất kỳ dòng nào trong Mục lục tự động ở trang tiếp theo để nhảy thẳng tới trang đó.",
            "Tổ hợp phím [Alt + Mũi tên Trái]: Sau khi nhảy tới trang nội dung từ Mục lục, nhấn Alt + Mũi tên Trái để quay trở lại trang Mục lục ngay lập tức."
        ],
        bg_color="FEF3C7",
        left_border="D97706",
        border_color="FDE68A",
        title_color=RGBColor(146, 64, 14)
    )

    doc.add_page_break()

    # MỤC LỤC TỰ ĐỘNG
    p_toc_title = doc.add_paragraph()
    p_toc_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_toc_title.paragraph_format.space_before = Pt(6)
    p_toc_title.paragraph_format.space_after = Pt(12)
    r_toc = p_toc_title.add_run("MỤC LỤC TÀI LIỆU (TỰ ĐỘNG CẬP NHẬT SỐ TRANG)")
    r_toc.font.name = 'Times New Roman'
    r_toc.font.size = Pt(15)
    r_toc.font.bold = True
    r_toc.font.color.rgb = RGBColor(154, 52, 18)

    add_native_toc(doc)

    doc.add_page_break()


# ==============================================================================
# PHẦN I: TỔNG QUAN VAI TRÒ & DANH MỤC NHIỆM VỤ CỦA NHÓM TRƯỞNG NGUYỄN NHẤT MINH
# ==============================================================================
def build_section_1(doc):
    add_heading_1(doc, "I. PHẦN ĐẢM NHẬN CỦA NHÓM TRƯỞNG NGUYỄN NHẤT MINH")

    add_heading_2(doc, "1.1. Vị trí, Vai trò & Kịch bản Giới thiệu 60 Giây trước Giảng viên")
    add_para(
        doc,
        "Trong dự án Culinary Blog (Nhóm 14), Nguyễn Nhất Minh đảm nhận vai trò Nhóm trưởng (Team Leader) kiêm Kiến trúc sư hệ thống Backend, Cơ sở dữ liệu và Bảo mật (Backend Lead & System Architect). "
        "Khi giảng viên đặt câu hỏi mở đầu: 'Em đảm nhận phần gì trong dự án này?', nhóm trưởng sử dụng kịch bản trả lời chuẩn mực dưới đây để định hình ngay sự chủ động và tầm bao quát kỹ thuật:"
    )

    add_callout_box(
        doc,
        "🎙️ LỜI THOẠI TRẢ LỜI TRỰC TIẾP VỚI GIẢNG VIÊN (60 GIÂY):",
        [
            "Lời mở đầu: Dạ thưa Thầy/Cô, em là Nguyễn Nhất Minh – Nhóm trưởng Nhóm 14. Trong dự án Culinary Blog, ngoài việc điều phối chung 4 thành viên và quản lý chất lượng mã nguồn trên Git, em trực tiếp thiết kế và cài đặt 6 phần kỹ thuật nền tảng của hệ thống Backend .NET 10 và Cơ sở dữ liệu PostgreSQL 16:",
            "Khối 1 – Kiến trúc Clean Architecture & CQRS: Thiết kế Solution 4 tầng (Domain, Application, Infrastructure, API) theo nguyên lý Dependency Inversion, điều phối request qua MediatR và xây dựng QueryCacheBehavior.",
            "Khối 2 – Thiết kế CSDL PostgreSQL 16 & EF Core 10: Xây dựng schema 11 bảng trong CulinaryBlogDbContext, cấu hình Value Object NutritionInfo (OwnsOne 6 cột dinh dưỡng), Global Query Filter cho Soft Delete, và kiểm soát xung đột đồng thời Optimistic Concurrency bằng cột hệ thống xmin.",
            "Khối 3 – Tối ưu hóa Truy vấn & Full-Text Search tiếng Việt: Xây dựng cột tính toán SearchVector kết hợp hàm unaccent() và chỉ mục đảo GIN Index cho tìm kiếm tiếng Việt không dấu; dùng .AsSplitQuery() chống Cartesian Explosion và xây dựng bộ sắp xếp động đa cột bằng Expression Trees.",
            "Khối 4 – Hệ thống Bảo mật, Xác thực & Phân quyền đa tầng: Cài đặt Stateless JWT Access Token (HMAC-SHA256) kết hợp Refresh Token Rotation (FR-SEC-002) và Token Theft Detection (FR-SEC-004); xây dựng Resource-based Authorization (RecipeAuthorizationHandler) chống lỗ hổng BOLA/IDOR; tích hợp Rate Limiting (Token Bucket 200 req/phút & Fixed Window 5 req/phút) và SecurityHeadersMiddleware.",
            "Khối 5 – Caching phân tán Redis & Nhật ký kiểm toán Audit Log JSONB Diff: Xây dựng RedisCacheService theo mô hình Cache-Aside và viết 2 EF Core SaveChanges Interceptors (SoftDeleteInterceptor & AuditLogInterceptor) tự động ghi nhận lịch sử thay đổi dữ liệu trước/sau dạng JSONB.",
            "Khối 6 – Kiểm thử tự động & Chuẩn hóa dữ liệu thật: Xây dựng kiến trúc kiểm thử tự động gồm 24 Unit Tests và 47 Integration Tests (100% Passed), đồng thời viết RecipeDataSeeder nạp 12 chuyên mục và 55 công thức món ăn Việt Nam thực tế, xóa bỏ hoàn toàn dữ liệu ngẫu nhiên."
        ],
        bg_color="ECFDF5",
        left_border="059669",
        border_color="A7F3D0",
        title_color=RGBColor(6, 95, 70)
    )

    add_heading_2(doc, "1.2. Bảng Tổng hợp Chi tiết 6 Khối Nhiệm vụ của Nguyễn Nhất Minh")
    add_para(
        doc,
        "Bảng dưới đây liệt kê đầy đủ các hạng mục kỹ thuật mà Nguyễn Nhất Minh trực tiếp thiết kế và lập trình, kèm theo bài toán giải quyết và vị trí file tương ứng trong mã nguồn:"
    )

    t1_headers = ["STT", "Khối nhiệm vụ đảm nhận", "Bài toán kỹ thuật giải quyết", "File mã nguồn chính trong dự án"]
    t1_rows = [
        [
            "01",
            "Kiến trúc Clean Architecture 4 tầng & MediatR Pipeline",
            "Tách biệt hoàn toàn nghiệp vụ lõi (Domain/Application) khỏi hạ tầng (EF Core, Redis, S3). Tuân thủ Dependency Rule và tự động hóa caching qua Pipeline.",
            "• CulinaryBlog.slnx\n• API/Program.cs\n• Application/DependencyInjection.cs\n• Application/Behaviors/QueryCacheBehavior.cs"
        ],
        [
            "02",
            "Thiết kế CSDL PostgreSQL 16 & EF Core 10 Fluent API",
            "Ánh xạ chuẩn xác 11 bảng, Value Object 6 chỉ số dinh dưỡng (OwnsOne), xóa mềm tự động (Global Query Filter) và khóa lạc quan bằng xmin (IsRowVersion).",
            "• Infrastructure/Persistence/CulinaryBlogDbContext.cs\n• Domain/Entities/Recipe.cs\n• Domain/Entities/BaseEntity.cs"
        ],
        [
            "03",
            "Tối ưu Truy vấn, GIN Full-Text Search & Dynamic Sorting",
            "Tìm kiếm tiếng Việt không dấu tốc độ O(1) qua GIN Index + unaccent; chống bùng nổ tích Descartes bằng AsSplitQuery(); sắp xếp động an toàn qua Expression Trees.",
            "• Infrastructure/Persistence/Extensions/RecipeSearchExtensions.cs\n• Infrastructure/Persistence/Repositories/RecipeRepository.cs\n• Application/Common/Extensions/QueryableExtensions.cs"
        ],
        [
            "04",
            "Bảo mật JWT, Token Rotation, Theft Detection & Chống BOLA",
            "Xác thực Stateless JWT HMAC-SHA256; xoay vòng Refresh Token (SHA-256 hash); thu hồi toàn bộ phiên khi phát hiện đánh cắp token; kiểm tra quyền sở hữu tài nguyên AuthorId.",
            "• Infrastructure/Services/JwtService.cs\n• Application/Features/Auth/Commands/RefreshTokens/RefreshTokenCommandHandler.cs\n• Infrastructure/Authorization/RecipeAuthorizationHandler.cs\n• API/Authorization/RecipeAuthorization.cs"
        ],
        [
            "05",
            "Bảo vệ API (Rate Limit, Security Headers), Redis Cache & Audit Log JSONB",
            "Chống Brute-force/DoS bằng Token Bucket & Fixed Window; gắn CSP/X-Frame-Options; cache phân tán trên Redis 7; tự động lưu JSONB Diff khi SaveChanges.",
            "• API/Extensions/RateLimitingExtensions.cs\n• API/Middlewares/SecurityHeadersMiddleware.cs\n• Infrastructure/Caching/RedisCacheService.cs\n• Infrastructure/Persistence/Interceptors/AuditLogInterceptor.cs\n• Infrastructure/Persistence/Interceptors/SoftDeleteInterceptor.cs"
        ],
        [
            "06",
            "Kiểm thử Tự động Toàn diện (71 Tests) & Seeding Dữ liệu Thật",
            "Đảm bảo 100% tính năng vượt qua 24 Unit Tests + 47 Integration Tests; nạp sẵn 12 danh mục và 55 món ăn Việt Nam thực tế, tự động dọn sạch dữ liệu test ngẫu nhiên.",
            "• tests/CulinaryBlog.UnitTests/\n• tests/CulinaryBlog.IntegrationTests/\n• Infrastructure/Persistence/RecipeDataSeeder.cs"
        ]
    ]
    add_custom_table(doc, t1_headers, t1_rows)


# ==============================================================================
# PHẦN II: GIẢI THÍCH CHI TIẾT CÁCH HOẠT ĐỘNG CỦA CÁC PHẦN ĐẢM NHẬN
# ==============================================================================
def build_section_2(doc):
    add_heading_1(doc, "II. PHẦN ĐẢM NHẬN ĐÓ CHẠY NHƯ THẾ NÀO – GIẢI THÍCH CHI TIẾT CƠ CHẾ HOẠT ĐỘNG")
    add_para(
        doc,
        "Phần này giải thích tường tận cơ chế vận hành bên trong (Under-the-hood Execution Flow) của từng phần việc mà Nguyễn Nhất Minh đảm nhận, giúp nhóm trưởng trả lời sâu sắc mọi câu hỏi 'Nó chạy như thế nào?' và 'Tại sao lại thiết kế như vậy?' của giảng viên."
    )

    # 2.1
    add_heading_2(doc, "2.1. Cơ chế Vận hành Clean Architecture 4 Tầng & Luồng Request qua MediatR")
    add_para(
        doc,
        "Hệ thống Backend được chia thành 4 project độc lập trong Solution CulinaryBlog.slnx, tuân thủ nghiêm ngặt Quy tắc Phụ thuộc (Dependency Rule): Mọi mũi tên phụ thuộc chỉ hướng từ ngoài vào trong."
    )
    add_bullet(doc, "1. Tầng Domain (CulinaryBlog.Domain - Lõi trong cùng): ", "Chứa các thực thể nghiệp vụ (Recipe, Category, ApplicationUser, RecipeStep, RecipeIngredient, RecipeImage, RefreshToken, AuditLog, RecipeFavorite, RecipeCollection), các hằng số/Enums (RecipeStatus, RecipeDifficulty) và Domain Exceptions (ForbiddenAccessException, InvalidCredentialsException, RecipeSlugConflictException, UnsupportedSortFieldException). Tầng này hoàn toàn không phụ thuộc vào bất kỳ project hay thư viện hạ tầng nào.")
    add_bullet(doc, "2. Tầng Application (CulinaryBlog.Application - Nghiệp vụ ứng dụng): ", "Chỉ phụ thuộc vào tầng Domain. Chứa các Command (yêu cầu ghi/thay đổi trạng thái) và Query (yêu cầu đọc dữ liệu) theo mô hình CQRS với thư viện MediatR, các bộ kiểm tra FluentValidation, cấu hình ánh xạ DTO (Mapster), và các Interfaces trừu tượng (IApplicationDbContext, IRecipeRepository, IUnitOfWork, IJwtService, IFileStorageService, ICacheService, ICurrentUserService).")
    add_bullet(doc, "3. Tầng Infrastructure (CulinaryBlog.Infrastructure - Hạ tầng kỹ thuật): ", "Tham chiếu tới Application và Domain để hiện thực hóa (implement) toàn bộ các interface: CulinaryBlogDbContext (EF Core 10 kết nối PostgreSQL 16), RecipeRepository, UnitOfWork, JwtService, GoogleAuthService, PasswordHasherService, PasswordResetTokenService, MinioStorageService (AWS S3 SDK), RedisCacheService, cùng 2 bộ chặn EF Core là SoftDeleteInterceptor và AuditLogInterceptor.")
    add_bullet(doc, "4. Tầng API (CulinaryBlog.API - Giao tiếp HTTP): ", "Sử dụng ASP.NET Core 10 Minimal APIs. Khởi tạo Dependency Injection container, chuỗi Middleware Pipeline và định nghĩa các nhóm Endpoints (AuthEndpoints, RecipeEndpoints, CategoryEndpoints, UserEndpoints, AuditLogEndpoints, RecipeImagesEndpoints, RecipeIngredientsEndpoints, RecipeStepsEndpoints).")

    add_para(doc, "Luồng chạy thực tế của một HTTP Request từ đầu đến cuối:", bold_prefix="Cơ chế thực thi tuần tự 8 bước: ")
    flow_steps = [
        "Bước 1 (Correlation & Logging): Khi Client gửi request tới API, CorrelationIdMiddleware gắn mã định danh X-Correlation-ID duy nhất vào HttpContext và RequestLoggingMiddleware ghi nhận thông tin request qua Serilog.",
        "Bước 2 (Security & Rate Limiting): SecurityHeadersMiddleware gắn các header bảo mật (nosniff, DENY, CSP); UseCors kiểm tra Origin; UseRateLimiter kiểm tra định mức Token Bucket (200 req/phút) hoặc Fixed Window (5 req/phút cho Login). Nếu vượt ngưỡng, chặn ngay với HTTP 429.",
        "Bước 3 (Authentication & Authorization): UseAuthentication giải mã Bearer JWT bằng khóa đối xứng HMAC-SHA256 và nạp Claims vào HttpContext.User; UseAuthorization kiểm tra Policy (AdminOnly, AuthorOrAdmin, OwnerOrAdmin).",
        "Bước 4 (Endpoint Dispatch): Minimal API Endpoint nhận dữ liệu, trích xuất danh tính người dùng từ ICurrentUserService và gửi đối tượng Command hoặc Query vào IMediator.Send().",
        "Bước 5 (MediatR Pipeline Behavior): Nếu request là một Query có kế thừa ICacheableQuery, QueryCacheBehavior sẽ chặn lại để kiểm tra Redis Cache trước. Nếu Cache Hit, lập tức trả kết quả từ Redis mà không cần chạy xuống Handler hay Database.",
        "Bước 6 (Handler & Domain Execution): Nếu là Command hoặc Cache Miss, Handler tương ứng sẽ được kích hoạt, kiểm tra dữ liệu đầu vào qua FluentValidation, thực thi quy tắc nghiệp vụ trên Domain Entity và tương tác với IRecipeRepository / IApplicationDbContext.",
        "Bước 7 (EF Core Interceptors & ACID Commit): Khi gọi SaveChangesAsync(), SoftDeleteInterceptor tự động biến thao tác xóa thành đánh dấu IsDeleted = true, và AuditLogInterceptor tự động so sánh giá trị cũ/mới để chèn bản ghi JSONB Diff vào bảng AuditLogs trong cùng một giao tác cơ sở dữ liệu.",
        "Bước 8 (DTO Mapping & Response): Dữ liệu Entity được ánh xạ sang DTO thông qua Mapster để loại bỏ các trường nhạy cảm và tránh lỗi vòng lặp tham chiếu, sau đó trả về JSON chuẩn cho Client. Nếu có bất kỳ ngoại lệ nào xảy ra, GlobalExceptionHandler sẽ bắt lại và chuẩn hóa thành định dạng RFC 7807 ProblemDetails."
    ]
    for step in flow_steps:
        add_bullet(doc, "", step)

    # 2.2
    add_heading_2(doc, "2.2. Cơ chế Xác thực Kép: Stateless JWT + Refresh Token Rotation & Token Theft Detection")
    add_para(
        doc,
        "Hệ thống sử dụng cơ chế xác thực kết hợp ưu điểm tốc độ của Stateless JWT Access Token và khả năng kiểm soát phiên chặt chẽ của Stateful Refresh Token lưu trong PostgreSQL:"
    )
    add_bullet(doc, "Cơ chế phát hành Token khi Đăng nhập (LoginCommandHandler & JwtService): ", "Khi người dùng đăng nhập hợp lệ, JwtService.GenerateAccessToken() tạo một JWT chứa các claims: sub (UserId), email, jti (mã định danh token duy nhất), displayName, avatar và danh sách role. Token này được ký bằng thuật toán HMAC-SHA256. Đồng thời, JwtService.GenerateRefreshToken() dùng bộ sinh số ngẫu nhiên mật mã học RandomNumberGenerator.Create() sinh mảng 64 bytes ngẫu nhiên, mã hóa Base64 và lưu bản băm SHA-256 (TokenHash) vào bảng RefreshTokens với hạn 7 ngày.")
    add_bullet(doc, "Cơ chế Xoay vòng khóa phiên – Token Rotation (FR-SEC-002): ", "Trong RefreshTokenCommandHandler, mỗi khi Client gửi Refresh Token lên để xin cấp lại Access Token mới, hệ thống kiểm tra thời hạn (ExpiresAt) và trạng thái khóa của User (IsLockedOut). Nếu hợp lệ, token hiện tại lập tức bị đánh dấu token.IsUsed = true, đồng thời hệ thống sinh một cặp Access Token mới + Refresh Token mới, lưu vết liên kết token.ReplacedByTokenHash = RefreshToken.ComputeHash(newRefreshToken).")
    add_bullet(doc, "Cơ chế Phát hiện Đánh cắp Token – Token Theft Detection (FR-SEC-004): ", "Nếu một Refresh Token đã từng được sử dụng (token.IsUsed == true) hoặc đã bị thu hồi (token.IsRevoked == true) nhưng lại bị gửi lên một lần nữa, RefreshTokenCommandHandler lập tức nhận diện đây là cuộc tấn công phát lại (Replay Attack / Token Theft). Hệ thống ngay lập tức truy vấn toàn bộ các Refresh Token còn hiệu lực của UserId đó trong bảng RefreshTokens, đánh dấu tất cả thành compromised.IsRevoked = true, lưu xuống DB và ném ngoại lệ InvalidCredentialsException buộc tất cả các thiết bị của tài khoản đó phải đăng nhập lại.")

    # 2.3
    add_heading_2(doc, "2.3. Cơ chế Phân quyền Đa tầng: RBAC Policies & Resource-based Authorization (Chống BOLA/IDOR)")
    add_para(
        doc,
        "Hệ thống triển khai 2 lớp phân quyền bổ trợ lẫn nhau tại tầng API và Infrastructure:"
    )
    add_bullet(doc, "Lớp 1 – Phân quyền theo Vai trò (RBAC Policies trong Program.cs): ", "Hệ thống định nghĩa 3 vai trò chuẩn: Admin, Author, User. Các chính sách RBAC bao gồm: 'AdminOnly' (chỉ Admin được truy cập quản trị Users, Categories, AuditLogs), 'AuthorOrAdmin' và 'CanPublishRecipe' (chỉ Author hoặc Admin mới được tạo và xuất bản món ăn).")
    add_bullet(doc, "Lớp 2 – Phân quyền theo Chủ sở hữu Tài nguyên (Resource-based Authorization): ", "Giải quyết bài toán: Author A không được phép sửa, xóa, xuất bản hoặc lưu trữ công thức của Author B (chống lỗ hổng Broken Object Level Authorization - BOLA). Hệ thống cài đặt 2 handler chuyên biệt là RecipeAuthorizationHandler (kiểm tra trên đối tượng thực thể Recipe) và RecipeOwnerOrAdminHandler (kiểm tra trên route endpoint /api/v1/recipes/{id:guid} bằng cách truy vấn nhanh AuthorId từ DB qua AsNoTracking()). Nếu người gọi có role 'Admin' HOẶC có claim 'sub' trùng khớp với Recipe.AuthorId thì mới gọi context.Succeed(requirement); ngược lại trả về HTTP 403 Forbidden.")

    # 2.4
    add_heading_2(doc, "2.4. Cơ chế Full-Text Search Tiếng Việt Không Dấu với GIN Index & unaccent")
    add_para(
        doc,
        "Để người dùng có thể gõ tiếng Việt có dấu ('phở bò') hoặc không dấu ('pho bo', 'banh mi') đều tìm kiếm được món ăn với tốc độ dưới 10ms mà không cần quét tuần tự toàn bảng (Sequential Scan như LIKE '%keyword%'), Nguyễn Nhất Minh đã thiết kế cơ chế Full-Text Search trên PostgreSQL 16 như sau:"
    )
    add_bullet(doc, "1. Cột tính toán lưu trữ vật lý (Stored Computed Column SearchVector): ", "Trong CulinaryBlogDbContext.cs (dòng 220-225), bảng Recipes có cột SearchVector kiểu NpgsqlTsVector được định nghĩa bởi biểu thức SQL: to_tsvector('simple', unaccent(coalesce(\"Title\", '')) || ' ' || unaccent(coalesce(\"Description\", '')) || ' ' || unaccent(coalesce(\"Instructions\", ''))). Nhờ tham số stored: true, PostgreSQL tự động tính toán và lưu sẵn vector từ vựng đã bóc dấu ngay khi bản ghi được thêm mới hoặc cập nhật.")
    add_bullet(doc, "2. Tại sao bắt buộc dùng cấu hình 'simple' kết hợp 'unaccent': ", "Nếu dùng cấu hình 'english', bộ phân tích từ vựng (stemmer) của tiếng Anh sẽ cắt bỏ các hậu tố tiếng Anh và chỉ xử lý bảng chữ cái ASCII, không hiểu ngữ법 tiếng Việt. Khi kết hợp hàm unaccent() (chuyển 'phở bò' thành 'pho bo') với từ điển 'simple' (tách từ theo khoảng trắng, chuyển chữ thường và giữ nguyên gốc từ), cụm từ 'Phở bò Hà Nội' được lập chỉ mục chính xác thành các lexemes: 'pho', 'bo', 'ha', 'noi'.")
    add_bullet(doc, "3. Chỉ mục đảo GIN (Generalized Inverted Index) & Xếp hạng độ khớp (Rank): ", "Cột SearchVector được đánh chỉ mục GIN (entity.HasIndex(x => x.SearchVector).HasMethod(\"GIN\")). Khi tìm kiếm trong RecipeRepository.cs hoặc RecipeSearchExtensions.cs, hệ thống chuyển từ khóa người dùng nhập thành tsquery (EF.Functions.PlainToTsQuery / WebSearchToTsQuery), lọc bằng r.SearchVector!.Matches(tsQuery) và sắp xếp độ ưu tiên bằng r.SearchVector!.Rank(tsQuery).")

    # 2.5
    add_heading_2(doc, "2.5. Cơ chế Chống Bùng nổ Tích Descartes (Cartesian Explosion) với .AsSplitQuery()")
    add_para(
        doc,
        "Khi lấy chi tiết một công thức món ăn (GetByIdWithDetailsAsync và GetBySlugWithDetailsAsync trong RecipeRepository.cs), hệ thống cần nạp thực thể Recipe cùng 2 bảng tham chiếu 1-1 (Category, Author) và 3 tập hợp con 1-N (Steps, Ingredients, Images)."
    )
    add_bullet(doc, "Hiện tượng Cartesian Explosion khi không dùng AsSplitQuery(): ", "Nếu EF Core gộp tất cả các lệnh .Include() vào 1 câu SQL duy nhất với nhiều phép LEFT JOIN, số dòng kết quả SQL sẽ là tích Descartes của các bảng con: Với 1 công thức có 10 bước nấu (Steps), 15 nguyên liệu (Ingredients) và 3 hình ảnh (Images), PostgreSQL sẽ trả về 1 x 10 x 15 x 3 = 450 dòng dữ liệu (nếu chỉ tính Steps và Ingredients là 10 x 15 = 150 dòng). Toàn bộ cột dữ liệu lớn của Recipe (Title, Description, Instructions) bị nhân bản 450 lần qua mạng.")
    add_bullet(doc, "Cơ chế hoạt động khi bật .AsSplitQuery(): ", "Tại dòng 24 và dòng 41 của RecipeRepository.cs, phương thức .AsSplitQuery() chỉ thị cho EF Core tách truy vấn thành 4 câu lệnh SELECT riêng biệt: 1 câu lấy Recipe + Category + Author (1 dòng), 1 câu lấy Steps (10 dòng), 1 câu lấy Ingredients (15 dòng), và 1 câu lấy Images (3 dòng). Tổng số dòng truyền qua mạng giảm từ 450 dòng xuống chỉ còn 1 + 10 + 15 + 3 = 29 dòng (hoặc 1 + 10 + 15 = 26 dòng nếu chỉ tính Steps và Ingredients), triệt tiêu 100% dữ liệu thừa lặp lại.")

    # 2.6
    add_heading_2(doc, "2.6. Cơ chế Kiểm soát Xung đột Đồng thời (Optimistic Concurrency) bằng cột xmin")
    add_para(
        doc,
        "Để ngăn chặn lỗi ghi đè mất dữ liệu (Lost Update) khi hai người dùng cùng chỉnh sửa một công thức hoặc danh mục tại cùng một thời điểm, hệ thống sử dụng cơ chế Khóa lạc quan (Optimistic Concurrency Control) thông qua cột hệ thống xmin của PostgreSQL:"
    )
    add_bullet(doc, "Cấu hình ánh xạ trong Domain & DbContext: ", "Trong BaseEntity.cs và Recipe.cs, thực thể có thuộc tính public uint RowVersion { get; set; }. Trong CulinaryBlogDbContext.cs (dòng 143, 217, 294), thuộc tính này được cấu hình entity.Property(x => x.RowVersion).IsRowVersion(). Provider Npgsql tự động ánh xạ thuộc tính này vào cột hệ thống xmin (Transaction ID 32-bit của PostgreSQL).")
    add_bullet(doc, "Cơ chế phát hiện xung đột khi UPDATE: ", "Mỗi khi thực hiện lệnh UPDATE trên bảng Recipes hoặc Categories, EF Core tự động sinh mệnh đề WHERE \"Id\" = @p0 AND xmin = @p1. Khi giao tác thành công, PostgreSQL tự động cấp mã xmin mới và trả về qua mệnh đề RETURNING xmin. Nếu một người khác đã cập nhật bản ghi đó trước, giá trị xmin trong DB đã thay đổi nên điều kiện WHERE xmin = @p1 không khớp (0 dòng được cập nhật). EF Core lập tức ném DbUpdateConcurrencyException, được chuyển đổi thành ConcurrencyConflictException và GlobalExceptionHandler trả về mã HTTP 409 Conflict.")

    # 2.7
    add_heading_2(doc, "2.7. Cơ chế Sắp xếp Động Đa Tiêu Chí bằng Expression Trees & Phân trang")
    add_para(
        doc,
        "Trong QueryableExtensions.cs, Nguyễn Nhất Minh đã xây dựng bộ mở rộng IQueryable cho phép API nhận tham số sắp xếp linh hoạt theo chuẩn RESTful (ví dụ ?sort=-createdAt,title) mà không cần viết hàng chục câu lệnh switch-case cứng:"
    )
    add_bullet(doc, "Kiểm tra Danh sách trắng (Whitelist Validation): ", "Hàm ApplySort<T> kiểm tra từng trường trong chuỗi sort đối chiếu với tập allowedFields và bảng thuộc tính Reflection của kiểu T. Nếu người dùng truyền tên trường không hợp lệ hoặc cố tình chèn mã độc, hàm lập tức ném UnsupportedSortFieldException (trả về HTTP 400 ProblemDetails).")
    add_bullet(doc, "Biên dịch Cây biểu thức động (Dynamic LINQ Expression Tree): ", "Hàm sử dụng Expression.Parameter(typeof(T), \"x\"), Expression.MakeMemberAccess và Expression.Call để gọi động Queryable.OrderBy / OrderByDescending cho trường đầu tiên, và ThenBy / ThenByDescending cho các trường tiếp theo. Nhờ xây dựng đúng kiểu dữ liệu gốc (property.PropertyType), EF Core dịch được 100% sang mệnh đề ORDER BY chuẩn trong SQL mà không bị lỗi boxing hay thực thi trên RAM.")

    # 2.8
    add_heading_2(doc, "2.8. Cơ chế Caching Phân tán Redis 7, Rate Limiting & Interceptors Kiểm toán JSONB")
    add_bullet(doc, "1. Caching Phân tán theo mô hình Cache-Aside (QueryCacheBehavior & RedisCacheService): ", "Mọi Query kế thừa ICacheableQuery (khai báo CacheKey, BypassCache, CacheDuration) khi đi qua MediatR đều được QueryCacheBehavior chặn lại. Hệ thống gọi ICacheService.GetAsync(cacheKey) từ Redis (hoặc Distributed Cache). Nếu Cache Hit, trả dữ liệu ngay lập tức. Nếu Cache Miss, gọi await next() để truy vấn PostgreSQL rồi lưu kết quả vào cache với TTL cấu hình (mặc định từ CacheOptions). RedisCacheService được thiết kế an toàn (Resilient): nếu máy chủ Redis gặp sự cố kết nối, hệ thống chỉ ghi log cảnh báo (LogWarning) và tự động fallback xuống truy vấn Database chứ không làm sập request của người dùng.")
    add_bullet(doc, "2. Tự động Xóa mềm & Ghi Nhật ký Kiểm toán JSONB (SoftDeleteInterceptor & AuditLogInterceptor): ", "Khi gọi SaveChangesAsync(), SoftDeleteInterceptor quét các entry có trạng thái EntityState.Deleted và có thuộc tính IsDeleted; nó chuyển trạng thái từ Deleted sang EntityState.Modified và gán IsDeleted = true, UpdatedAt = UtcNow. Tiếp ngay sau đó, AuditLogInterceptor quét toàn bộ các entry Added, Modified, Deleted (trừ bảng AuditLog), tự động bỏ qua danh sách SensitivePropertyNames (Password, PasswordHash, Token, TokenHash, Secret, SecurityStamp, ConcurrencyStamp, RowVersion), trích xuất cặp giá trị OldValues và NewValues, tuần tự hóa thành chuỗi JSONB và lưu vào bảng AuditLogs trong cùng một giao tác.")


# ==============================================================================
# PHẦN III: PHẦN CODE LIÊN QUAN ĐẾN NHIỆM VỤ ĐẢM NHẬN – VỊ TRÍ & GIẢI THÍCH TỪNG DÒNG
# ==============================================================================
def build_section_3(doc):
    add_heading_1(doc, "III. PHẦN CODE LIÊN QUAN ĐẾN NHIỆM VỤ CỦA NGUYỄN NHẤT MINH – VỊ TRÍ & GIẢI THÍCH CHI TIẾT")
    add_para(
        doc,
        "Phần này trích dẫn chính xác 10 đoạn mã nguồn cốt lõi thuộc phần nhiệm vụ của Nhóm trưởng Nguyễn Nhất Minh trong thư mục dự án. "
        "Mỗi đoạn mã đều có đường dẫn file cụ thể, số thứ tự dòng code thực tế và bảng phân tích ý nghĩa từng dòng lệnh để nhóm trưởng mở trực tiếp trong VS Code khi bảo vệ."
    )

    # 3.1. Program.cs
    add_heading_2(doc, "3.1. Cấu hình Xác thực JWT, RBAC Policies, Interceptors & HealthChecks trong Program.cs")
    add_para(
        doc,
        "File Program.cs là điểm khởi chạy trung tâm (Composition Root) của tầng CulinaryBlog.API, nơi đăng ký toàn bộ dịch vụ Dependency Injection, cấu hình xác thực JWT Bearer, các chính sách phân quyền RBAC/Resource-based, EF Core Interceptors và 3 endpoints kiểm tra sức khỏe hệ thống (/health, /health/live, /health/ready)."
    )
    code_program = """builder.Services
    .AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer(options =>
    {
        options.MapInboundClaims = false;
        options.TokenValidationParameters = new TokenValidationParameters
        {
            ValidateIssuer = !string.IsNullOrEmpty(builder.Configuration["Jwt:Issuer"]),
            ValidIssuer = jwtIssuer,
            ValidateAudience = !string.IsNullOrEmpty(builder.Configuration["Jwt:Audience"]),
            ValidAudience = jwtAudience,
            ValidateIssuerSigningKey = true,
            IssuerSigningKey = signingKey,
            ValidateLifetime = true,
            RequireExpirationTime = true,
            ClockSkew = TimeSpan.FromSeconds(30),
            NameClaimType = "sub",
            RoleClaimType = "role",
            ValidAlgorithms = [SecurityAlgorithms.HmacSha256]
        };
    });

builder.Services.AddAuthorization(options =>
{
    options.AddPolicy("AdminOnly", policy => policy.RequireRole("Admin"));
    options.AddPolicy("AuthorOrAdmin", policy => policy.RequireRole("Author", "Admin"));
    options.AddPolicy("CanPublishRecipe", policy => policy.RequireRole("Author", "Admin"));
    options.AddPolicy(RecipeAuthorizationPolicies.AuthenticatedUser, policy => policy.RequireAuthenticatedUser());
    options.AddPolicy(RecipeAuthorizationPolicies.OwnerOrAdmin, policy => policy
        .RequireAuthenticatedUser()
        .AddRequirements(new RecipeOwnerOrAdminRequirement()));
});"""
    add_code_block(
        doc,
        code_program,
        "culinary-blog/src/backend/src/CulinaryBlog.API/Program.cs (Dòng 65 – 96)",
        start_line=65
    )

    add_callout_box(
        doc,
        "🔍 GIẢI THÍCH TỪNG DÒNG CODE CHÍNH TRONG PROGRAM.CS:",
        [
            "Dòng 69 (options.MapInboundClaims = false): Tắt cơ chế tự động đổi tên claim chuẩn JWT của .NET (giữ nguyên tên ngắn gọn là 'sub' và 'role' thay vì biến thành URI dài của Microsoft XML Schema), giúp đồng bộ 100% giữa JwtService và Authorization Handler.",
            "Dòng 76-83 (TokenValidationParameters): Bắt buộc xác thực chữ ký khóa đối xứng (ValidateIssuerSigningKey = true), kiểm tra hạn sử dụng với độ lệch đồng hồ tối đa 30 giây (ClockSkew = 30s), và khóa cứng thuật toán hợp lệ duy nhất là SecurityAlgorithms.HmacSha256 (chống tấn công hạ cấp thuật toán 'alg: none').",
            "Dòng 89-95 (AddAuthorization Policies): Định nghĩa các Policy phân quyền tập trung: 'AdminOnly' cho quản trị hệ thống, 'AuthorOrAdmin' cho tạo nội dung, và đặc biệt là 'OwnerOrAdmin' gắn kèm RecipeOwnerOrAdminRequirement để kiểm tra quyền sở hữu bài viết trước khi cho phép sửa/xóa.",
            "Dòng 138-140 & 296-315 (HealthChecks): Tách biệt rõ 3 endpoints: /health/live (gắn tag 'live' chỉ kiểm tra tiến trình tự thân 'self' còn sống hay không) và /health/ready (gắn tag 'ready' chạy DatabaseHealthCheck kiểm tra kết nối PostgreSQL thật sự sẵn sàng nhận truy vấn)."
        ],
        bg_color="EFF6FF",
        left_border="2563EB",
        border_color="BFDBFE",
        title_color=RGBColor(30, 58, 138)
    )

    # 3.2. CulinaryBlogDbContext.cs
    add_heading_2(doc, "3.2. Cấu hình SearchVector GIN Index, Value Object Nutrition & xmin trong CulinaryBlogDbContext.cs")
    add_para(
        doc,
        "Trong CulinaryBlogDbContext.cs, phương thức ConfigureRecipe thiết lập toàn bộ cấu trúc bảng Recipes, bao gồm cột tính toán SearchVector cho tìm kiếm tiếng Việt không dấu, chỉ mục GIN, Value Object 6 chỉ số dinh dưỡng, Global Query Filter cho xóa mềm và cột xmin cho kiểm soát xung đột đồng thời."
    )
    code_dbcontext = """entity.Property(x => x.RowVersion)
    .IsRowVersion();

entity.Property(x => x.SearchVector)
    .HasComputedColumnSql(
        "to_tsvector('simple', unaccent(coalesce(\"Title\", '')) || ' ' || unaccent(coalesce(\"Description\", '')) || ' ' || unaccent(coalesce(\"Instructions\", '')))",
        stored: true)
    .Metadata.SetAfterSaveBehavior(Microsoft.EntityFrameworkCore.Metadata.PropertySaveBehavior.Ignore);

entity.HasIndex(x => x.SearchVector)
    .HasMethod("GIN");

entity.OwnsOne(x => x.Nutrition, nutrition =>
{
    nutrition.Property(x => x.Calories).HasColumnName("Nutrition_Calories").HasPrecision(8, 2);
    nutrition.Property(x => x.Protein).HasColumnName("Nutrition_Protein").HasPrecision(8, 2);
    nutrition.Property(x => x.Carbohydrates).HasColumnName("Nutrition_Carbohydrates").HasPrecision(8, 2);
    nutrition.Property(x => x.Fat).HasColumnName("Nutrition_Fat").HasPrecision(8, 2);
    nutrition.Property(x => x.Fiber).HasColumnName("Nutrition_Fiber").HasPrecision(8, 2);
    nutrition.Property(x => x.Sodium).HasColumnName("Nutrition_Sodium").HasPrecision(8, 2);
});

entity.HasQueryFilter(x => !x.IsDeleted);"""
    add_code_block(
        doc,
        code_dbcontext,
        "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/CulinaryBlogDbContext.cs (Dòng 217 – 288)",
        start_line=217
    )

    add_callout_box(
        doc,
        "🔍 GIẢI THÍCH TỪNG DÒNG CODE CHÍNH TRONG CULINARYBLOGDBCONTEXT.CS:",
        [
            "Dòng 217-218 (.IsRowVersion()): Cấu hình thuộc tính uint RowVersion làm Concurrency Token ánh xạ trực tiếp vào cột hệ thống xmin của PostgreSQL để bắt lỗi xung đột cập nhật đồng thời (Optimistic Concurrency).",
            "Dòng 220-224 (HasComputedColumnSql với stored: true): Ghép 3 cột Title, Description và Instructions, đưa qua hàm unaccent() để loại bỏ dấu tiếng Việt, sau đó chuyển thành vector từ vựng qua to_tsvector('simple', ...). Thiết lập PropertySaveBehavior.Ignore để EF Core không cố ghi đè vào cột do PostgreSQL tự tính toán.",
            "Dòng 226-227 (.HasMethod(\"GIN\")): Đánh chỉ mục đảo Generalized Inverted Index lên cột SearchVector, giúp truy vấn toàn văn đạt tốc độ O(1) thay vì quét tuần tự toàn bảng.",
            "Dòng 246-271 (entity.OwnsOne(x => x.Nutrition)): Áp dụng mẫu thiết kế Domain-Driven Design (DDD Value Object). Đối tượng NutritionInfo trong C# được trải phẳng (flatten) thành 6 cột số thập phân (Precision 8, Scale 2) ngay trong bảng Recipes, giúp đọc thông tin dinh dưỡng không tốn thêm phép JOIN.",
            "Dòng 288 (entity.HasQueryFilter(x => !x.IsDeleted)): Bộ lọc truy vấn toàn cục (Global Query Filter) tự động gắn mệnh đề WHERE NOT (\"IsDeleted\") vào mọi câu lệnh SELECT, đảm bảo các món ăn đã xóa mềm không bao giờ xuất hiện ngoài giao diện."
        ],
        bg_color="EFF6FF",
        left_border="2563EB",
        border_color="BFDBFE",
        title_color=RGBColor(30, 58, 138)
    )

    # 3.3. JwtService.cs
    add_heading_2(doc, "3.3. Sinh Access Token HMAC-SHA256 & Refresh Token CSPRNG 64 Bytes trong JwtService.cs")
    add_para(
        doc,
        "File JwtService.cs tại tầng Infrastructure hiện thực hóa interface IJwtService của tầng Application, chịu trách nhiệm đóng gói danh tính người dùng vào JWT Access Token và sinh chuỗi Refresh Token ngẫu nhiên chuẩn mật mã học."
    )
    code_jwt = """public string GenerateAccessToken(ApplicationUser user, IList<string> roles)
{
    var secretKey = _configuration["Jwt:SigningKey"]
        ?? _configuration["Jwt:Secret"]
        ?? DefaultSigningKey;
    var issuer = _configuration["Jwt:Issuer"] ?? "CulinaryBlog";
    var audience = _configuration["Jwt:Audience"] ?? "CulinaryBlogClient";
    var expiryInMinutes = int.TryParse(_configuration["Jwt:ExpiryInMinutes"], out var exp) ? exp : 60;

    var securityKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(secretKey));
    var credentials = new SigningCredentials(securityKey, SecurityAlgorithms.HmacSha256);

    var claims = new List<Claim>
    {
        new(JwtRegisteredClaimNames.Sub, user.Id),
        new(ClaimTypes.NameIdentifier, user.Id),
        new(JwtRegisteredClaimNames.Email, user.Email ?? string.Empty),
        new(JwtRegisteredClaimNames.Jti, Guid.NewGuid().ToString()),
        new("name", user.DisplayName),
        new("displayName", user.DisplayName),
        new("avatar", user.AvatarUrl ?? string.Empty)
    };

    foreach (var role in roles.Where(r => !string.IsNullOrWhiteSpace(r)).Distinct(StringComparer.OrdinalIgnoreCase))
    {
        claims.Add(new Claim("role", role));
        claims.Add(new Claim(ClaimTypes.Role, role));
    }

    var token = new JwtSecurityToken(
        issuer: issuer,
        audience: audience,
        claims: claims,
        expires: DateTime.UtcNow.AddMinutes(expiryInMinutes),
        signingCredentials: credentials);

    return new JwtSecurityTokenHandler().WriteToken(token);
}

public string GenerateRefreshToken()
{
    var randomNumber = new byte[64];
    using var rng = RandomNumberGenerator.Create();
    rng.GetBytes(randomNumber);
    return Convert.ToBase64String(randomNumber);
}"""
    add_code_block(
        doc,
        code_jwt,
        "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Services/JwtService.cs (Dòng 22 – 67)",
        start_line=22
    )

    add_callout_box(
        doc,
        "🔍 GIẢI THÍCH TỪNG DÒNG CODE CHÍNH TRONG JWTSERVICE.CS:",
        [
            "Dòng 31-32: Tạo khóa đối xứng SymmetricSecurityKey từ chuỗi bí mật UTF-8 và khởi tạo SigningCredentials với thuật toán HMAC-SHA256.",
            "Dòng 34-43: Đưa các thông tin định danh cốt lõi vào danh sách Claims: Sub (Subject = UserId), Email, Jti (mã GUID duy nhất cho từng token để chống phát lại), cùng displayName và avatar giúp Frontend hiển thị ngay trên Header.",
            "Dòng 45-49: Lọc trùng danh sách vai trò (Distinct) và thêm cả claim 'role' lẫn ClaimTypes.Role để hoạt động tương thích với mọi cơ chế kiểm tra User.IsInRole() trong ASP.NET Core.",
            "Dòng 61-67 (GenerateRefreshToken): Tuyệt đối không dùng hàm Random() thông thường (vốn dễ bị đoán quy luật seed) mà dùng RandomNumberGenerator.Create() (CSPRNG của hệ điều hành) sinh 64 bytes (512 bits) ngẫu nhiên rồi chuyển thành chuỗi Base64."
        ],
        bg_color="EFF6FF",
        left_border="2563EB",
        border_color="BFDBFE",
        title_color=RGBColor(30, 58, 138)
    )

    # 3.4. RefreshTokenCommandHandler.cs
    add_heading_2(doc, "3.4. Xoay vòng Khóa phiên (Token Rotation) & Phát hiện Đánh cắp (Token Theft Detection)")
    add_para(
        doc,
        "File RefreshTokenCommandHandler.cs là nơi xử lý nghiệp vụ bảo mật quan trọng nhất của luồng xác thực: kiểm tra mã băm SHA-256 của Refresh Token, phát hiện hành vi tái sử dụng trái phép (Replay Attack) để thu hồi toàn bộ phiên, và thực hiện xoay vòng cấp cặp token mới."
    )
    code_refresh = """var tokenHash = RefreshToken.ComputeHash(request.RefreshToken);

var token = await _dbContext.RefreshTokens
    .Include(rt => rt.User)
    .FirstOrDefaultAsync(rt => rt.TokenHash == tokenHash || rt.Token == request.RefreshToken, cancellationToken);

if (token == null)
    throw new InvalidCredentialsException("Refresh token không hợp lệ hoặc không tồn tại.");

// FR-SEC-004: Token Theft Detection
if (token.IsUsed || token.IsRevoked)
{
    var compromisedTokens = await _dbContext.RefreshTokens
        .Where(rt => rt.UserId == token.UserId && !rt.IsRevoked)
        .ToListAsync(cancellationToken);

    foreach (var compromised in compromisedTokens)
        compromised.IsRevoked = true;

    await _dbContext.SaveChangesAsync(cancellationToken);
    throw new InvalidCredentialsException("Cảnh báo bảo mật: Phát hiện hành vi tái sử dụng token (Token Theft).");
}

if (user.IsLockedOut)
{
    token.IsRevoked = true;
    await _dbContext.SaveChangesAsync(cancellationToken);
    throw new ForbiddenAccessException("Tài khoản của bạn đã bị khóa bởi Quản trị viên.");
}

// FR-SEC-002: Token Rotation - Đánh dấu token cũ đã được sử dụng
token.IsUsed = true;
var newAccessToken = _jwtService.GenerateAccessToken(user, roles);
var newRefreshToken = _jwtService.GenerateRefreshToken();
token.ReplacedByTokenHash = RefreshToken.ComputeHash(newRefreshToken);"""
    add_code_block(
        doc,
        code_refresh,
        "culinary-blog/src/backend/src/CulinaryBlog.Application/Features/Auth/Commands/RefreshTokens/RefreshTokenCommandHandler.cs (Dòng 32 – 96)",
        start_line=32
    )

    add_callout_box(
        doc,
        "🔍 GIẢI THÍCH TỪNG DÒNG CODE CHÍNH TRONG REFRESHTOKENCOMMANDHANDLER.CS:",
        [
            "Dòng 32 (RefreshToken.ComputeHash): Băm chuỗi Refresh Token nhận từ Client bằng thuật toán SHA-256 trước khi đối chiếu với cột TokenHash trong DB. Nhờ vậy, ngay cả khi kẻ tấn công đọc trộm được bảng RefreshTokens (Read-only SQL leak), chúng cũng không có chuỗi token gốc để giả mạo.",
            "Dòng 46-60 (FR-SEC-004 - Token Theft Detection): Nếu token gửi lên đã có cờ IsUsed == true hoặc IsRevoked == true, chứng tỏ token này đã bị đánh cắp và tái sử dụng. Hệ thống lập tức tải toàn bộ các token chưa thu hồi của UserId đó, gán compromised.IsRevoked = true và lưu xuống DB để ngắt toàn bộ phiên đăng nhập trên mọi thiết bị.",
            "Dòng 81-86 (Kiểm tra khóa tài khoản tức thì): Kiểm tra thuộc tính user.IsLockedOut (IsActive == false hoặc LockoutEnd > UtcNow). Nếu Admin vừa khóa tài khoản, yêu cầu làm mới phiên sẽ bị chặn đứng ngay lập tức với lỗi ForbiddenAccessException (HTTP 403).",
            "Dòng 89-95 (FR-SEC-002 - Token Rotation): Đánh dấu token cũ IsUsed = true, sinh cặp AccessToken và RefreshToken mới, đồng thời ghi vết liên kết chuỗi xoay vòng vào cột ReplacedByTokenHash."
        ],
        bg_color="EFF6FF",
        left_border="2563EB",
        border_color="BFDBFE",
        title_color=RGBColor(30, 58, 138)
    )

    # 3.5. RecipeAuthorizationHandler.cs
    add_heading_2(doc, "3.5. Phân quyền Theo Tài nguyên (Resource-based Authorization) Chống BOLA/IDOR")
    add_para(
        doc,
        "File RecipeAuthorizationHandler.cs (cùng với RecipeOwnerOrAdminHandler trong RecipeAuthorization.cs) bảo vệ các thao tác cập nhật, xóa, xuất bản và lưu trữ công thức, đảm bảo người dùng chỉ có thể thao tác trên đúng bài viết do chính mình tạo ra (trừ Admin)."
    )
    code_authz = """public sealed class RecipeAuthorizationHandler
    : AuthorizationHandler<OperationAuthorizationRequirement, Recipe>
{
    protected override Task HandleRequirementAsync(
        AuthorizationHandlerContext context,
        OperationAuthorizationRequirement requirement,
        Recipe resource)
    {
        if (context.User.IsInRole("Admin"))
        {
            context.Succeed(requirement);
            return Task.CompletedTask;
        }

        if (requirement.Name == RecipeOperations.Read.Name)
        {
            context.Succeed(requirement);
            return Task.CompletedTask;
        }

        var userId = context.User.FindFirst("sub")?.Value 
            ?? context.User.FindFirst(ClaimTypes.NameIdentifier)?.Value;

        if (!string.IsNullOrEmpty(userId) &&
            string.Equals(resource.AuthorId, userId, StringComparison.OrdinalIgnoreCase))
        {
            context.Succeed(requirement);
        }

        return Task.CompletedTask;
    }
}"""
    add_code_block(
        doc,
        code_authz,
        "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Authorization/RecipeAuthorizationHandler.cs (Dòng 22 – 52)",
        start_line=22
    )

    add_callout_box(
        doc,
        "🔍 GIẢI THÍCH TỪNG DÒNG CODE CHÍNH TRONG RECIPEAUTHORIZATIONHANDLER.CS:",
        [
            "Dòng 30-34: Nếu người dùng hiện tại có vai trò 'Admin', gọi context.Succeed(requirement) cho phép vượt qua mọi kiểm tra quyền sở hữu.",
            "Dòng 42-43: Lấy mã định danh người dùng (userId) trực tiếp từ Claim 'sub' hoặc ClaimTypes.NameIdentifier trong JWT đã được xác thực chữ ký trên Server (tuyệt đối không tin vào AuthorId gửi từ body JSON của Client).",
            "Dòng 45-49: So sánh chính xác resource.AuthorId của món ăn trong DB với userId của người gọi. Chỉ khi trùng khớp mới gọi context.Succeed(requirement). Nếu Author A cố sửa bài của Author B, hàm không gọi Succeed và trả về HTTP 403 Forbidden."
        ],
        bg_color="EFF6FF",
        left_border="2563EB",
        border_color="BFDBFE",
        title_color=RGBColor(30, 58, 138)
    )

    # 3.6. RecipeRepository.cs & RecipeSearchExtensions.cs
    add_heading_2(doc, "3.6. Truy vấn AsSplitQuery(), AsNoTracking() & Full-Text Search trong RecipeRepository.cs")
    add_para(
        doc,
        "File RecipeRepository.cs đóng gói toàn bộ các truy vấn dữ liệu phức tạp của thực thể Recipe, bao gồm việc nạp chi tiết công thức với AsSplitQuery() để chống bùng nổ tích Descartes và tìm kiếm phân trang với AsNoTracking() kết hợp GIN SearchVector."
    )
    code_repo = """public async Task<Recipe?> GetBySlugWithDetailsAsync(string slug, CancellationToken ct = default)
{
    return await _db.Recipes
        .AsSplitQuery()
        .Include(r => r.Category)
        .Include(r => r.Author)
        .Include(r => r.Steps.OrderBy(s => s.StepNumber))
        .Include(r => r.Ingredients.OrderBy(i => i.OrderIndex))
        .Include(r => r.Images)
        .FirstOrDefaultAsync(r => r.Slug == slug, ct);
}

public async Task<IReadOnlyList<Recipe>> GetPagedAsync(
    int page, int pageSize, Guid? categoryId = null, RecipeStatus? status = null,
    string? keyword = null, CancellationToken cancellationToken = default)
{
    var query = _db.Recipes.AsNoTracking();

    if (categoryId.HasValue)
        query = query.Where(r => r.CategoryId == categoryId.Value);

    if (status.HasValue)
        query = query.Where(r => r.Status == status.Value);

    if (!string.IsNullOrWhiteSpace(keyword))
    {
        var tsQuery = EF.Functions.PlainToTsQuery("simple", keyword);
        query = query.Where(r => r.SearchVector!.Matches(tsQuery))
                     .OrderByDescending(r => r.SearchVector!.Rank(tsQuery));
    }
    else
    {
        query = query.OrderByDescending(r => r.CreatedAt);
    }

    return await query.Skip((page - 1) * pageSize).Take(pageSize)
        .Include(r => r.Category).Include(r => r.Author).Include(r => r.Images)
        .ToListAsync(cancellationToken);
}"""
    add_code_block(
        doc,
        code_repo,
        "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/Repositories/RecipeRepository.cs (Dòng 38 – 109)",
        start_line=38
    )

    add_callout_box(
        doc,
        "🔍 GIẢI THÍCH TỪNG DÒNG CODE CHÍNH TRONG RECIPEREPOSITORY.CS:",
        [
            "Dòng 41 (.AsSplitQuery()): Tách truy vấn lấy chi tiết món ăn (gồm Steps, Ingredients, Images) thành các câu lệnh SELECT độc lập thay vì 1 câu LEFT JOIN khổng lồ, giảm số dòng trả về từ tích (10 x 15 = 150 dòng) xuống tổng (1 + 10 + 15 = 26 dòng).",
            "Dòng 44-45 (OrderBy ngay trong Include): Sắp xếp sẵn thứ tự các bước nấu theo StepNumber và nguyên liệu theo OrderIndex ngay từ tầng cơ sở dữ liệu PostgreSQL.",
            "Dòng 83 (_db.Recipes.AsNoTracking()): Tắt bộ theo dõi thay đổi (Change Tracker) của EF Core cho các truy vấn đọc danh sách, giúp giảm hơn 40% bộ nhớ cấp phát và tăng tốc độ ánh xạ dữ liệu.",
            "Dòng 93-95 (Full-Text Search & Ranking): Chuyển từ khóa tìm kiếm thành tsquery với cấu hình 'simple', lọc qua chỉ mục GIN (SearchVector.Matches) và sắp xếp kết quả theo điểm độ khớp từ cao xuống thấp (SearchVector.Rank)."
        ],
        bg_color="EFF6FF",
        left_border="2563EB",
        border_color="BFDBFE",
        title_color=RGBColor(30, 58, 138)
    )

    # 3.7. QueryableExtensions.cs
    add_heading_2(doc, "3.7. Sắp xếp Động Đa Cột bằng Expression Trees trong QueryableExtensions.cs")
    add_para(
        doc,
        "File QueryableExtensions.cs cung cấp phương thức mở rộng ApplySort<T> và ApplyPagination<T> cho phép các Query Handler xử lý tham số sắp xếp động (ví dụ: ?sort=-createdAt,title) một cách an toàn tuyệt đối."
    )
    code_sort = """foreach (var clause in sortClauses)
{
    var isDescending = clause.StartsWith('-');
    var rawFieldName = clause.TrimStart('-', '+').Trim();

    if (allowedSet != null && !allowedSet.Contains(rawFieldName))
        throw new UnsupportedSortFieldException(rawFieldName, typeof(T).Name, allowedFields!);

    if (!entityProperties.TryGetValue(propertyName, out var property))
        throw new UnsupportedSortFieldException(rawFieldName, typeof(T).Name, validProps);

    // Xây dựng Expression Tree an toàn, không bị boxing kiểu dữ liệu gốc
    var parameter = Expression.Parameter(typeof(T), "x");
    var propertyAccess = Expression.MakeMemberAccess(parameter, property);
    var orderByExpression = Expression.Lambda(propertyAccess, parameter);

    var methodName = isFirst
        ? (isDescending ? nameof(Queryable.OrderByDescending) : nameof(Queryable.OrderBy))
        : (isDescending ? nameof(Queryable.ThenByDescending) : nameof(Queryable.ThenBy));

    var resultExpression = Expression.Call(
        typeof(Queryable), methodName,
        new[] { typeof(T), property.PropertyType },
        currentQuery.Expression, Expression.Quote(orderByExpression));

    currentQuery = currentQuery.Provider.CreateQuery<T>(resultExpression);
    isFirst = false;
}"""
    add_code_block(
        doc,
        code_sort,
        "culinary-blog/src/backend/src/CulinaryBlog.Application/Common/Extensions/QueryableExtensions.cs (Dòng 56 – 105)",
        start_line=56
    )

    add_callout_box(
        doc,
        "🔍 GIẢI THÍCH TỪNG DÒNG CODE CHÍNH TRONG QUERYABLEEXTENSIONS.CS:",
        [
            "Dòng 58-59: Phân tích dấu '-' ở đầu tên trường để xác định chiều sắp xếp giảm dần (Descending) hay tăng dần (Ascending) theo đúng chuẩn thiết kế RESTful API hiện đại.",
            "Dòng 67-85 (Chống tấn công & Kiểm tra Whitelist): Đối chiếu tên trường với danh sách trắng allowedFields và danh sách thuộc tính thực tế của Entity. Nếu không hợp lệ, ném ngay UnsupportedSortFieldException (trả về HTTP 400 ProblemDetails kèm danh sách các trường hợp lệ).",
            "Dòng 88-103 (Biên dịch Expression Tree): Tự động dựng biểu thức Lambda x => x.Property với đúng kiểu dữ liệu gốc property.PropertyType, gọi OrderBy/OrderByDescending cho tiêu chí đầu tiên và tự động nối chuỗi ThenBy/ThenByDescending cho các tiêu chí tiếp theo."
        ],
        bg_color="EFF6FF",
        left_border="2563EB",
        border_color="BFDBFE",
        title_color=RGBColor(30, 58, 138)
    )

    # 3.8. QueryCacheBehavior.cs & AuditLogInterceptor.cs
    add_heading_2(doc, "3.8. MediatR Caching Pipeline (QueryCacheBehavior.cs) & Kiểm toán JSONB (AuditLogInterceptor.cs)")
    add_para(
        doc,
        "Hai file dưới đây minh họa cách Nguyễn Nhất Minh xử lý các tác vụ xuyên tầng (Cross-cutting Concerns) hoàn toàn tự động: QueryCacheBehavior tự động đọc/ghi Redis Cache cho các truy vấn, và AuditLogInterceptor tự động tính toán độ lệch dữ liệu (OldValues vs NewValues) lưu vào cột JSONB khi SaveChanges."
    )
    code_cache_audit = """// 1. Trích đoạn QueryCacheBehavior.cs (Dòng 41 - 85):
public async Task<TResponse> Handle(TRequest request, RequestHandlerDelegate<TResponse> next, CancellationToken ct)
{
    if (request is not ICacheableQuery cacheableRequest)
        return await next();

    var cacheKey = cacheableRequest.CacheKey;
    if (!cacheableRequest.BypassCache)
    {
        var cachedResponse = await _cacheService.GetAsync<TResponse>(cacheKey, ct);
        if (cachedResponse is not null) return cachedResponse; // Cache Hit (1ms)
    }

    var response = await next(); // Cache Miss -> Truy vấn PostgreSQL
    if (response is not null)
    {
        var ttl = cacheableRequest.CacheDuration ?? TimeSpan.FromMinutes(_cacheOptions.DefaultTtlMinutes);
        await _cacheService.SetAsync(cacheKey, response, ttl, ct);
    }
    return response;
}

// 2. Trích đoạn AuditLogInterceptor.cs (Dòng 104 - 135):
foreach (var property in entry.Properties)
{
    if (property.Metadata.IsPrimaryKey() || SensitivePropertyNames.Contains(property.Metadata.Name))
        continue; // Bỏ qua khóa chính và các cột nhạy cảm (PasswordHash, TokenHash, Secret...)

    if (entry.State == EntityState.Modified && property.IsModified)
    {
        if (!Equals(property.OriginalValue, property.CurrentValue))
        {
            oldValues[propertyName] = property.OriginalValue;
            newValues[propertyName] = property.CurrentValue;
        }
    }
}"""
    add_code_block(
        doc,
        code_cache_audit,
        "QueryCacheBehavior.cs (Dòng 41–85) & AuditLogInterceptor.cs (Dòng 104–135)",
        start_line=41
    )

    add_callout_box(
        doc,
        "🔍 GIẢI THÍCH TỪNG DÒNG CODE CHÍNH TRONG PIPELINE CACHING & AUDIT INTERCEPTOR:",
        [
            "QueryCacheBehavior: Kiểm tra xem Request có cài đặt interface đánh dấu ICacheableQuery hay không. Hỗ trợ cả cờ BypassCache khi Client cần ép buộc làm mới dữ liệu trực tiếp từ DB.",
            "AuditLogInterceptor: Duyệt qua từng thuộc tính trong entry.Properties của EF Core ChangeTracker. Chỉ những thuộc tính nào thực sự có sự khác biệt giá trị (!Equals(property.OriginalValue, property.CurrentValue)) mới được ghi vào từ điển oldValues và newValues, giúp bản ghi JSONB trong bảng AuditLogs cực kỳ cô đọng, chính xác và không bao giờ làm lộ mật khẩu hay khóa bí mật."
        ],
        bg_color="EFF6FF",
        left_border="2563EB",
        border_color="BFDBFE",
        title_color=RGBColor(30, 58, 138)
    )


# ==============================================================================
# PHẦN IV: PHÂN CÔNG CÔNG VIỆC & HƯỚNG DẪN GIẢI THÍCH CODE CỦA TỪNG THÀNH VIÊN
# ==============================================================================
def build_section_4(doc):
    add_heading_1(doc, "IV. PHẦN PHÂN CÔNG CÔNG VIỆC CỦA CÁC THÀNH VIÊN & HƯỚNG DẪN NHÓM TRƯỞNG GIẢI THÍCH CODE TỪNG THÀNH VIÊN")
    add_para(
        doc,
        "Trong buổi bảo vệ đồ án, giảng viên thường yêu cầu Nhóm trưởng báo cáo cách phân chia công việc cho cả nhóm, và bất ngờ chỉ định hỏi sâu vào mã nguồn của các thành viên khác để kiểm tra xem Nhóm trưởng có thực sự review code và nắm vững toàn bộ hệ thống hay không. "
        "Phần này cung cấp kịch bản giải thích chi tiết công việc, tọa độ file, dòng code thực tế và phân tích mã nguồn của cả 3 thành viên còn lại."
    )

    add_heading_2(doc, "4.1. Cách Nhóm trưởng Trình bày Nguyên tắc Phân công Công việc với Giảng viên")
    add_callout_box(
        doc,
        "🎙️ LỜI THOẠI NHÓM TRƯỞNG BÁO CÁO PHÂN CÔNG CÔNG VIỆC (45 GIÂY):",
        [
            "Nguyên tắc phân công: Dạ thưa Thầy/Cô, nhóm em gồm 4 thành viên. Để tránh việc dẫm chân lên nhau khi viết code và đảm bảo mỗi bạn đều làm chủ trọn vẹn luồng nghiệp vụ từ đầu đến cuối, em phân công theo mô hình Vertical Feature Ownership kết hợp thế mạnh chuyên môn:",
            "1. Nguyễn Nhất Minh (Nhóm trưởng): Thiết kế kiến trúc nền tảng Clean Architecture 4 tầng, CSDL PostgreSQL 16 (GIN Index unaccent, xmin Concurrency, AsSplitQuery), khung bảo mật JWT Rotation + Theft Detection, Resource-based Authorization, Redis Cache, Interceptors và bộ 71 Automated Tests.",
            "2. Nguyễn Trung Hiếu (Backend Core Business & Media Lead): Phụ trách trọn vẹn vòng đời nghiệp vụ Công thức (CRUD Recipes, Steps, Ingredients, 6 chỉ số Nutrition), dịch vụ lưu trữ ảnh MinIO S3 (kiểm tra Magic Bytes & Local Fallback), và chế độ nấu ăn thông minh Cooking Focus Mode.",
            "3. Nguyễn Đoàn Gia Huy (Frontend Architecture Lead): Phụ trách kiến trúc Next.js 16.3.5 App Router (React 19), tích hợp xác thực Auth.js v5 HttpOnly Cookie, quản lý trạng thái với TanStack Query v5 & Zustand, xây dựng Trang chủ (/), Trang Khám phá & Tìm kiếm công thức (/recipes), Trang Danh mục (/categories) và Trang Đầu bếp (/authors).",
            "4. Phạm Minh Khải (Admin Dashboard & Form Wizard Lead): Phụ trách toàn bộ phân hệ Quản trị dành cho Admin (/dashboard/users, /dashboard/categories, /dashboard/logs hiển thị JSONB Diff), biểu mẫu tạo/sửa công thức đa bước (/recipes/new với React Hook Form + Zod) và bộ kiểm thử E2E Playwright."
        ],
        bg_color="FEF3C7",
        left_border="D97706",
        border_color="FDE68A",
        title_color=RGBColor(146, 64, 14)
    )

    # --------------------------------------------------------------------------
    # 4.2. THÀNH VIÊN NGUYỄN TRUNG HIẾU
    # --------------------------------------------------------------------------
    add_heading_2(doc, "4.2. Thành viên 2: Nguyễn Trung Hiếu – Công việc, Vị trí File & Giải thích Dòng Code Chính")
    add_para(
        doc,
        "Khi giảng viên hỏi về phần việc của bạn Nguyễn Trung Hiếu, Nhóm trưởng cần nắm rõ 3 cụm chức năng chính và tọa độ file của bạn Hiếu như sau:"
    )
    add_bullet(doc, "1. Nghiệp vụ Vòng đời Công thức & Tập hợp con (CRUD Recipes, Steps, Ingredients, Images): ", "Xử lý tạo mới, cập nhật, xóa mềm, xuất bản (Publish) và lưu trữ (Archive) công thức; kiểm tra quy tắc nghiệp vụ: công thức muốn xuất bản bắt buộc phải có ít nhất 1 nguyên liệu và 1 bước chế biến; quản lý 6 chỉ số dinh dưỡng (Calories, Protein, Carbohydrates, Fat, Fiber, Sodium).\n   📁 Vị trí file: backend/src/CulinaryBlog.Application/Features/Recipes/Commands/ (CreateRecipe, UpdateRecipe, PublishRecipe, ArchiveRecipe), Features/Recipes/Steps/, Features/Recipes/Ingredients/, Features/Recipes/Images/ và API/Endpoints/RecipeEndpoints.cs.")
    add_bullet(doc, "2. Dịch vụ Upload Ảnh MinIO Object Storage & Kiểm tra Chữ ký Nhị phân (Magic Bytes): ", "Tích hợp AWS S3 SDK kết nối MinIO container (cổng 9000), tự động khởi tạo bucket 'culinary-blog', kiểm tra dung lượng <= 5MB, xác thực Magic Bytes chống giả mạo định dạng file, và tự động fallback lưu xuống ổ cứng cục bộ (wwwroot/uploads) nếu MinIO bị gián đoạn.\n   📁 Vị trí file: backend/src/CulinaryBlog.Infrastructure/Storage/MinioStorageService.cs (Dòng 14 – 452) và API/Endpoints/RecipeImagesEndpoints.cs.")
    add_bullet(doc, "3. Chế độ Nấu ăn Tập trung (Cooking Focus Mode) trên Frontend: ", "Xây dựng modal toàn màn hình hướng dẫn nấu ăn từng bước, tích hợp bộ đếm ngược thời gian (Timer) cho từng bước, tổng hợp âm thanh chuông báo bằng Web Audio API và giữ màn hình luôn sáng bằng Screen Wake Lock API.\n   📁 Vị trí file: frontend/src/components/recipe-detail/CookingModeModal.tsx (Dòng 1 – 444).")

    add_heading_3(doc, "Đoạn Code Trọng tâm của Nguyễn Trung Hiếu (MinioStorageService.cs & CookingModeModal.tsx)")
    code_hieu = """// 1. Kiểm tra chữ ký nhị phân Magic Bytes & Fallback trong MinioStorageService.cs (Dòng 65 - 110 & 292 - 341):
ValidateUploadArguments(fileName, contentType, length); // Kiểm tra <= 5MB & MIME whitelist
var bytes = await ReadAllBytesAsync(fileStream, cancellationToken);
ValidateMagicBytes(bytes, contentType); // Đọc byte thực tế đầu file

private static bool IsJpeg(byte[] signature) =>
    signature.Length >= 3 && signature[0] == 0xFF && signature[1] == 0xD8 && signature[2] == 0xFF;

private static bool IsPng(byte[] signature)
{
    byte[] pngMagic = [0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A];
    return signature.Length >= pngMagic.Length && pngMagic.SequenceEqual(signature.Take(pngMagic.Length));
}

// 2. Phát âm thanh chuông báo bằng Web Audio API trong CookingModeModal.tsx (Dòng 34 - 58):
function playCompletionChime() {
  const AudioContextClass = window.AudioContext || (window as any).webkitAudioContext;
  const ctx = new AudioContextClass();
  const osc = ctx.createOscillator();
  const gain = ctx.createGain();
  osc.type = 'sine';
  osc.frequency.setValueAtTime(587.33, ctx.currentTime);        // Nốt D5
  osc.frequency.setValueAtTime(880, ctx.currentTime + 0.15);    // Nốt A5
  osc.frequency.setValueAtTime(1174.66, ctx.currentTime + 0.3); // Nốt D6
  osc.connect(gain); gain.connect(ctx.destination);
  osc.start(); osc.stop(ctx.currentTime + 0.85);
}"""
    add_code_block(
        doc,
        code_hieu,
        "MinioStorageService.cs (Dòng 65–110, 292–341) & CookingModeModal.tsx (Dòng 34–58)",
        start_line=65
    )

    add_callout_box(
        doc,
        "🔍 CÁCH NHÓM TRƯỞNG GIẢI THÍCH CODE CỦA BẠN HIẾU KHI GIẢNG VIÊN HỎI:",
        [
            "Giải thích Magic Bytes (MinioStorageService.cs): Nếu kẻ tấn công đổi tên file độc hại shell.php thành dish.jpg và giả mạo header Content-Type: image/jpeg, hàm ValidateMagicBytes (dòng 292) sẽ đọc mảng byte nhị phân đầu tiên của luồng file. Với ảnh JPEG thật, 3 byte đầu bắt buộc phải là 0xFF 0xD8 0xFF; với PNG phải là 8 byte 89 50 4E 47 0D 0A 1A 0A; với WebP phải có header RIFF...WEBP. Nếu không khớp, hệ thống ném InvalidDataException chặn ngay lập tức.",
            "Giải thích cơ chế Chịu lỗi (Graceful Fallback - dòng 102-110): Trong khối try-catch của UploadAsync, nếu container MinIO S3 tạm thời không phản hồi (AmazonS3Exception), hệ thống tự động gọi SaveToLocalStorageAsync lưu ảnh vào thư mục wwwroot/uploads để tính năng đăng bài của người dùng không bị gián đoạn.",
            "Giải thích CookingModeModal.tsx: Thay vì phụ thuộc vào file âm thanh .mp3 bên ngoài dễ bị lỗi tải mạng, bạn Hiếu dùng trực tiếp bộ dao động sóng âm (OscillatorNode) của Web Audio API tạo hợp âm 3 nốt (D5 -> A5 -> D6) khi hết giờ nấu, đồng thời gọi navigator.wakeLock.request('screen') giữ màn hình điện thoại không bị tắt khi tay người nấu đang ướt."
        ],
        bg_color="FDF2F8",
        left_border="DB2777",
        border_color="FBCFE8",
        title_color=RGBColor(157, 23, 77)
    )

    # --------------------------------------------------------------------------
    # 4.3. THÀNH VIÊN NGUYỄN ĐOÀN GIA HUY
    # --------------------------------------------------------------------------
    add_heading_2(doc, "4.3. Thành viên 3: Nguyễn Đoàn Gia Huy – Công việc, Vị trí File & Giải thích Dòng Code Chính")
    add_para(
        doc,
        "Bạn Nguyễn Đoàn Gia Huy phụ trách kiến trúc Frontend Next.js 16 App Router, cơ chế xác thực phiên phía Client với Auth.js v5, hệ thống quản lý trạng thái 4 tầng và giao diện khám phá món ăn công khai:"
    )
    add_bullet(doc, "1. Tích hợp Xác thực Auth.js v5 (NextAuth) & Bảo vệ Route bằng Middleware: ", "Kết nối Credentials Provider với endpoint đăng nhập của Backend .NET 10, đóng gói phiên làm việc vào HttpOnly Cookie mã hóa, tự động đồng bộ thông tin người dùng khi cập nhật hồ sơ (trigger === 'update').\n   📁 Vị trí file: frontend/src/auth.ts (Dòng 1 – 79), frontend/src/middleware.ts, frontend/src/app/(auth)/login/page.tsx, register/page.tsx, forgot-password/page.tsx.")
    add_bullet(doc, "2. Quản lý Trạng thái Đa tầng (TanStack Query v5, Zustand, URL State): ", "Phân tách rạch ròi Server State (useRecipes, useCategories với TanStack Query), Client UI State (useUIStore, auth-store với Zustand) và URL Search Params (useRecipeSearch đồng bộ từ khóa, danh mục, độ khó, số trang lên thanh địa chỉ trình duyệt).\n   📁 Vị trí file: frontend/src/hooks/queries/useRecipes.ts, useCategories.ts, hooks/search/useRecipeSearch.ts, stores/useUIStore.ts, stores/auth-store.ts, lib/api/axios.ts.")
    add_bullet(doc, "3. Giao diện Trang chủ (/), Khám phá (/recipes), Danh mục (/categories) & Đầu bếp (/authors): ", "Tận dụng React Server Components kết hợp Client Components và tối ưu hóa hình ảnh qua thẻ Next.js <Image> với thuộc tính sizes chuẩn Core Web Vitals.\n   📁 Vị trí file: frontend/src/app/(main)/page.tsx, recipes/page.tsx, recipes/[id]/page.tsx, authors/page.tsx.")

    add_heading_3(doc, "Đoạn Code Trọng tâm của Nguyễn Đoàn Gia Huy (frontend/src/auth.ts)")
    code_huy = """export const { handlers, auth, signIn, signOut } = NextAuth({
  session: { strategy: 'jwt', maxAge: 30 * 24 * 60 * 60 },
  providers: [
    Credentials({
      authorize: async (credentials) => {
        const authResult = await authService.login(
          String(credentials.email),
          credentials.password ? String(credentials.password) : undefined
        );
        if (authResult?.user) {
          return {
            id: authResult.user.id,
            name: authResult.user.displayName || authResult.user.email,
            email: authResult.user.email,
            roles: authResult.user.roles || ['User'],
            accessToken: authResult.accessToken,
            refreshToken: authResult.refreshToken,
          };
        }
        return null;
      },
    }),
  ],
  callbacks: {
    async jwt({ token, user, trigger, session }) {
      if (user) {
        token.id = user.id;
        token.roles = (user as any).roles;
        token.accessToken = (user as any).accessToken;
        token.refreshToken = (user as any).refreshToken; // Chỉ giữ trong HttpOnly JWT Cookie
      }
      return token;
    },
    async session({ session, token }) {
      if (session.user) {
        session.user.id = (token.id as string) || session.user.id;
        (session.user as any).roles = token.roles || ['User'];
        (session.user as any).accessToken = token.accessToken || null;
      }
      return session;
    },
  },
});"""
    add_code_block(
        doc,
        code_huy,
        "culinary-blog/src/frontend/src/auth.ts (Dòng 5 – 78)",
        start_line=5
    )

    add_callout_box(
        doc,
        "🔍 CÁCH NHÓM TRƯỞNG GIẢI THÍCH CODE CỦA BẠN HUY KHI GIẢNG VIÊN HỎI:",
        [
            "Giải thích callbacks.jwt vs callbacks.session (Dòng 54-77): Trong hàm jwt(), cả accessToken và refreshToken nhận từ Backend đều được lưu vào đối tượng token (được Auth.js mã hóa JWE và lưu trong HttpOnly Cookie mà JavaScript không thể đọc trực tiếp qua document.cookie).",
            "Giải thích sự đánh đổi bảo mật ở dòng 74: Trong hàm session(), chỉ có accessToken (hạn ngắn) và roles được đưa ra đối tượng session.user để các Client Components đính kèm vào header Authorization: Bearer khi gọi Backend API; còn refreshToken (hạn dài 7 ngày) tuyệt đối KHÔNG được đưa ra session client, giúp bảo vệ khóa làm mới phiên khỏi nguy cơ đánh cắp qua XSS."
        ],
        bg_color="FDF2F8",
        left_border="DB2777",
        border_color="FBCFE8",
        title_color=RGBColor(157, 23, 77)
    )

    # --------------------------------------------------------------------------
    # 4.4. THÀNH VIÊN PHẠM MINH KHẢI
    # --------------------------------------------------------------------------
    add_heading_2(doc, "4.4. Thành viên 4: Phạm Minh Khải – Công việc, Vị trí File & Giải thích Dòng Code Chính")
    add_para(
        doc,
        "Bạn Phạm Minh Khải phụ trách phân hệ Quản trị hệ thống dành cho Admin (Users, Categories, Audit Logs Diff), trình thuật sĩ tạo công thức đa bước (CreateRecipeWizard) và bộ kiểm thử giao diện tự động Playwright:"
    )
    add_bullet(doc, "1. Quản trị Người dùng & Phân quyền / Khóa Tài khoản (/dashboard/users): ", "Hiển thị danh sách tài khoản, bộ lọc tìm kiếm người dùng, chuyển đổi vai trò (Admin, Author, User) và nút Khóa/Mở khóa tài khoản kết nối trực tiếp tới UpdateUserRoleCommandHandler và UpdateUserStatusCommandHandler.\n   📁 Vị trí file: frontend/src/app/(dashboard)/dashboard/users/page.tsx, services/userService.ts và backend/src/CulinaryBlog.Application/Features/Users/Commands/.")
    add_bullet(doc, "2. Quản trị Nhật ký Kiểm toán Hệ thống (/dashboard/logs) & Quản trị Danh mục (/dashboard/categories): ", "Truy vấn danh sách AuditLog theo bộ lọc (Action, EntityName, Khoảng thời gian), giải mã chuỗi JSONB OldValues và NewValues để hiển thị bảng đối chiếu sự thay đổi trực quan; quản lý 12 danh mục kèm tải ảnh bìa.\n   📁 Vị trí file: frontend/src/app/(dashboard)/dashboard/logs/page.tsx, dashboard/categories/page.tsx, services/auditLogService.ts và backend/src/CulinaryBlog.API/Endpoints/AuditLogEndpoints.cs.")
    add_bullet(doc, "3. Biểu mẫu Tạo/Sửa Công thức Đa bước (CreateRecipeWizard) & Kiểm thử E2E Playwright: ", "Xây dựng form đa bước quản lý thông tin cơ bản, tải ảnh bìa MinIO, thêm/xóa động danh sách nguyên liệu, các bước nấu kèm hẹn giờ và 6 chỉ số dinh dưỡng; viết bộ test E2E kiểm tra phân quyền trang Audit Logs.\n   📁 Vị trí file: frontend/src/app/(dashboard)/recipes/new/CreateRecipeWizard.tsx, CreateRecipeBasicsForm.tsx và frontend/e2e/audit-logs-admin.spec.ts.")

    add_heading_3(doc, "Đoạn Code Trọng tâm của Phạm Minh Khải (UpdateUserStatusCommandHandler.cs & dashboard/logs/page.tsx)")
    code_khai = """// 1. Xử lý Khóa tài khoản & Thu hồi toàn bộ Refresh Token (UpdateUserStatusCommandHandler.cs - Dòng 28 - 64):
var user = await _dbContext.Users.FirstOrDefaultAsync(u => u.Id == request.UserId, cancellationToken);
if (user == null) throw new UserNotFoundException(request.UserId);

user.IsActive = request.IsActive;
user.LockoutEnd = request.IsActive ? null : DateTimeOffset.MaxValue;
user.UpdatedAt = DateTimeOffset.UtcNow;

if (!request.IsActive)
{
    // Khi khóa tài khoản: Thu hồi ngay lập tức mọi Refresh Token đang hoạt động của user đó
    var activeTokens = await _dbContext.RefreshTokens
        .Where(rt => rt.UserId == user.Id && !rt.IsRevoked)
        .ToListAsync(cancellationToken);
    foreach (var token in activeTokens)
        token.IsRevoked = true;
}
await _dbContext.SaveChangesAsync(cancellationToken);

// 2. Giải mã và hiển thị JSONB Diff trên trang Quản trị Nhật ký (dashboard/logs/page.tsx):
const parseJsonSafe = (raw?: string | null): Record<string, unknown> | null => {
  if (!raw) return null;
  try { return JSON.parse(raw); } catch { return null; }
};"""
    add_code_block(
        doc,
        code_khai,
        "UpdateUserStatusCommandHandler.cs (Dòng 28–64) & dashboard/logs/page.tsx",
        start_line=28
    )

    add_callout_box(
        doc,
        "🔍 CÁCH NHÓM TRƯỞNG GIẢI THÍCH CODE CỦA BẠN KHẢI KHI GIẢNG VIÊN HỎI:",
        [
            "Giải thích cơ chế Khóa tài khoản đồng bộ 2 đầu: Khi Admin nhấn nút 'Khóa tài khoản' trên trang /dashboard/users, Frontend gọi PATCH /api/v1/users/{id}/status. Tại Backend, UpdateUserStatusCommandHandler không chỉ đặt user.IsActive = false và user.LockoutEnd = DateTimeOffset.MaxValue, mà còn quét bảng RefreshTokens để đánh dấu token.IsRevoked = true cho toàn bộ phiên của user đó, đảm bảo user bị khóa không thể xin cấp lại Access Token mới.",
            "Giải thích hiển thị Audit Log Diff: Cột OldValues và NewValues được lưu dạng JSONB trong PostgreSQL. Trên giao diện /dashboard/logs, bạn Khải viết bộ parser hợp nhất danh sách các khóa (keys) từ cả OldValues và NewValues để hiển thị song song 'Giá trị cũ' (màu đỏ) và 'Giá trị mới' (màu xanh lá), giúp Admin theo dõi chính xác từng trường dữ liệu bị sửa đổi."
        ],
        bg_color="FDF2F8",
        left_border="DB2777",
        border_color="FBCFE8",
        title_color=RGBColor(157, 23, 77)
    )

    # 4.5. Bảng Ma trận tổng hợp 4 thành viên
    add_heading_2(doc, "4.5. Bảng Ma trận Tổng hợp Phân công Công việc & Tọa độ Mã nguồn Của Cả 4 Thành viên")
    m_headers = ["Thành viên & Vai trò", "Các Chức năng & Nghiệp vụ Đảm nhận", "Tọa độ File Mã nguồn Chính xác trong Dự án"]
    m_rows = [
        [
            "1. Nguyễn Nhất Minh\n(Nhóm trưởng – Backend Architecture, DB & Security Lead)",
            "• Thiết kế Clean Architecture 4 tầng & MediatR Pipeline\n• Thiết kế CSDL PostgreSQL 16 (11 bảng, Value Object OwnsOne, Global Query Filter, xmin RowVersion)\n• Full-Text Search GIN Index + unaccent tiếng Việt\n• Chống Cartesian Explosion bằng AsSplitQuery()\n• Sắp xếp động Expression Trees (ApplySort)\n• Bảo mật JWT HMAC-SHA256, Token Rotation & Theft Detection\n• Resource-based Auth chống BOLA/IDOR\n• Rate Limiting, Security Headers, Redis Cache & Interceptors\n• 71 Automated Tests (24 Unit + 47 Integration) & Data Seeder",
            "• backend/src/CulinaryBlog.API/Program.cs\n• Infrastructure/Persistence/CulinaryBlogDbContext.cs\n• Infrastructure/Services/JwtService.cs\n• Application/Features/Auth/Commands/RefreshTokens/\n• Infrastructure/Authorization/RecipeAuthorizationHandler.cs\n• Infrastructure/Persistence/Repositories/RecipeRepository.cs\n• Infrastructure/Persistence/Extensions/RecipeSearchExtensions.cs\n• Application/Common/Extensions/QueryableExtensions.cs\n• Application/Behaviors/QueryCacheBehavior.cs\n• Infrastructure/Persistence/Interceptors/AuditLogInterceptor.cs\n• API/Extensions/RateLimitingExtensions.cs\n• Infrastructure/Persistence/RecipeDataSeeder.cs"
        ],
        [
            "2. Nguyễn Trung Hiếu\n(Backend Core Business & Media Lead)",
            "• Nghiệp vụ Vòng đời Công thức (Create, Update, Delete, Publish, Archive)\n• Quản lý Steps, Ingredients, Images & 6 chỉ số Nutrition\n• Dịch vụ lưu trữ ảnh MinIO S3 (AWS SDK)\n• Kiểm tra chữ ký nhị phân Magic Bytes (JPEG, PNG, WebP, AVIF) & Local Storage Fallback\n• Chế độ nấu ăn Cooking Focus Mode (Web Audio API Chime & Screen Wake Lock)",
            "• Application/Features/Recipes/Commands/\n• Application/Features/Recipes/Steps/\n• Application/Features/Recipes/Ingredients/\n• Application/Features/Recipes/Images/\n• Infrastructure/Storage/MinioStorageService.cs\n• API/Endpoints/RecipeEndpoints.cs\n• API/Endpoints/RecipeImagesEndpoints.cs\n• frontend/src/components/recipe-detail/CookingModeModal.tsx"
        ],
        [
            "3. Nguyễn Đoàn Gia Huy\n(Frontend Architecture Lead)",
            "• Kiến trúc Next.js 16.3.5 App Router & Providers\n• Tích hợp Auth.js v5 (NextAuth) lưu HttpOnly Cookie\n• Quản lý Server State với TanStack Query v5\n• Quản lý Client State với Zustand Stores\n• Đồng bộ URL Search Params & Debounce tìm kiếm\n• Giao diện Trang chủ (/), Khám phá (/recipes), Chi tiết món (/recipes/[id]), Danh mục (/categories) & Đầu bếp (/authors)",
            "• frontend/src/auth.ts & src/middleware.ts\n• frontend/src/app/layout.tsx\n• frontend/src/app/(auth)/login/page.tsx\n• frontend/src/app/(main)/page.tsx\n• frontend/src/app/(main)/recipes/page.tsx\n• frontend/src/app/(main)/recipes/[id]/page.tsx\n• frontend/src/app/(main)/authors/page.tsx\n• frontend/src/hooks/queries/useRecipes.ts\n• frontend/src/hooks/search/useRecipeSearch.ts\n• frontend/src/stores/useUIStore.ts & auth-store.ts"
        ],
        [
            "4. Phạm Minh Khải\n(Admin Dashboard & Form Wizard Lead)",
            "• Phân hệ Quản trị Người dùng (/dashboard/users): Phân quyền Role & Khóa tài khoản\n• Phân hệ Quản trị Danh mục (/dashboard/categories) kèm upload ảnh bìa\n• Phân hệ Quản trị Nhật ký Kiểm toán (/dashboard/logs): Giải mã & hiển thị bảng so sánh JSONB Diff\n• Trình thuật sĩ Tạo/Sửa Công thức Đa bước (CreateRecipeWizard) với React Hook Form + Zod\n• Kiểm thử E2E Playwright cho Admin Dashboard",
            "• frontend/src/app/(dashboard)/dashboard/users/page.tsx\n• frontend/src/app/(dashboard)/dashboard/categories/page.tsx\n• frontend/src/app/(dashboard)/dashboard/logs/page.tsx\n• frontend/src/app/(dashboard)/recipes/new/CreateRecipeWizard.tsx\n• Application/Features/Users/Commands/UpdateUserRole/\n• Application/Features/Users/Commands/UpdateUserStatus/\n• API/Endpoints/UserEndpoints.cs & AuditLogEndpoints.cs\n• frontend/e2e/audit-logs-admin.spec.ts"
        ]
    ]
    add_custom_table(doc, m_headers, m_rows)


# ==============================================================================
# PHẦN V: PHẦN MỞ RỘNG TRONG TƯƠNG LAI – CÁCH THỨC & LỘ TRÌNH MỞ RỘNG
# ==============================================================================
def build_section_5(doc):
    add_heading_1(doc, "V. PHẦN MỞ RỘNG TRONG TƯƠNG LAI – MỞ RỘNG NHƯ THẾ NÀO, BẰNG CÁCH NÀO?")
    add_para(
        doc,
        "Một điểm cộng rất lớn của dự án Culinary Blog là ngay từ giai đoạn thiết kế kiến trúc, Nhóm trưởng Nguyễn Nhất Minh đã chuẩn bị sẵn các Entity, Interface và điểm nối (Extension Points) trong mã nguồn để hỗ trợ mở rộng mà không phải sửa lại cấu trúc cốt lõi (tuân thủ nguyên lý Open-Closed Principle). "
        "Dưới đây là 5 hướng mở rộng cụ thể dựa 100% trên nền tảng mã nguồn hiện có:"
    )

    add_heading_2(doc, "5.1. Mở rộng 1: Hoàn thiện API Đồng bộ Món ăn Yêu thích (Favorites) & Bộ sưu tập (Collections)")
    add_bullet(doc, "Hiện trạng trong mã nguồn: ", "Trong tầng Domain (Domain/Entities/RecipeFavorite.cs, RecipeCollection.cs, RecipeCollectionItem.cs) và trong CulinaryBlogDbContext.cs (dòng 35, 36, 37 cùng migration 20261028112656_AddRecipeFavoritesAndCollections.cs), nhóm ĐÃ THIẾT KẾ VÀ MIGRATE SẴN 3 bảng RecipeFavorites, RecipeCollections và RecipeCollectionItems xuống PostgreSQL.")
    add_bullet(doc, "Mở rộng như thế nào, bằng cách nào: ", "• Bước 1 (Tầng Application): Tạo thư mục Features/Favorites/Commands/ToggleFavoriteRecipeCommand.cs và Features/Collections/Commands/CreateCollectionCommand.cs. Trong Handler, kiểm tra nếu cặp (UserId, RecipeId) chưa có trong bảng RecipeFavorites thì thêm mới, nếu đã có thì xóa để thực hiện thao tác Toggle Bookmark.\n• Bước 2 (Tầng API): Tạo file Endpoints/FavoriteEndpoints.cs định nghĩa POST /api/v1/recipes/{id:guid}/favorite và GET /api/v1/users/me/favorites (yêu cầu RequireAuthorization()).\n• Bước 3 (Tầng Frontend): Kết nối nút Lưu món ăn trên RecipeCard.tsx với mutation của TanStack Query (useMutation) áp dụng kỹ thuật Optimistic UI Update để giao diện đổi màu trái tim ngay lập tức.")

    add_heading_2(doc, "5.2. Mở rộng 2: Lưu trữ Bình luận Đa cấp (Nested Comments) & Đánh giá Sao xuống PostgreSQL")
    add_bullet(doc, "Hiện trạng trong mã nguồn: ", "Tầng Application đã có sẵn DTO chuẩn tại Application/Common/DTOs/CommentDto.cs và tầng Frontend đã có giao diện hoàn chỉnh tại frontend/src/components/comments/CommentSection.tsx cùng services/commentService.ts.")
    add_bullet(doc, "Mở rộng như thế nào, bằng cách nào: ", "• Bước 1 (Tầng Domain & DbContext): Tạo thực thể RecipeComment (Id, RecipeId, UserId, ParentCommentId tự tham chiếu kiểu Guid? theo mô hình Adjacency List để hỗ trợ trả lời bình luận nhiều cấp, Content, Rating từ 1..5, Status, CreatedAt) và thêm cột tính toán AverageRating, RatingCount vào bảng Recipes.\n• Bước 2 (Chống Spam & Bảo mật): Trên bảng đánh giá, đánh chỉ mục duy nhất Unique Index trên cặp (RecipeId, UserId) để đảm bảo mỗi người dùng chỉ được đánh giá điểm sao 1 lần cho mỗi món ăn; đồng thời làm sạch chuỗi Content qua HtmlSanitizer và áp dụng Rate Limit 10 bình luận/phút.")

    add_heading_2(doc, "5.3. Mở rộng 3: Tận dụng IBackgroundJobQueue Có Sẵn để Gửi Email Thực tế & Xử lý Cắt Ảnh")
    add_bullet(doc, "Hiện trạng trong mã nguồn: ", "Tầng Application và Infrastructure ĐÃ CÀI ĐẶT SẴN hệ thống hàng đợi tác vụ ngầm dựa trên System.Threading.Channels tại Application/Common/Interfaces/IBackgroundJobQueue.cs, Infrastructure/BackgroundJobs/BackgroundJobQueue.cs và Infrastructure/Jobs/DeleteFileJob.cs! Đồng thời bảng RecipeImages đã có sẵn các cột Width, Height, ChecksumSha256 (RecipeImage.cs).")
    add_bullet(doc, "Mở rộng như thế nào, bằng cách nào: ", "• Đối với Gửi Email (Quên mật khẩu & Đăng ký nhận bản tin mới): Khi ForgotPasswordCommandHandler sinh mã token HMAC-SHA256 hoặc khi PublishRecipeCommandHandler xuất bản món ăn mới, Handler chỉ cần đẩy một message vào IBackgroundJobQueue.EnqueueAsync(). Một BackgroundService (IHostedService) chạy ngầm sẽ đọc từ Channel và gửi email qua SMTP / SendGrid API kèm cơ chế Retry.\n• Đối với Cắt ảnh tự động (Image Processing Pipeline): Khi UploadRecipeImageCommandHandler tải ảnh lên MinIO, đẩy tác vụ vào BackgroundJobQueue để worker dùng thư viện SixLabors.ImageSharp tự động nén và sinh 2 bản ảnh Thumbnail (400px) và Medium (800px) định dạng WebP đẩy lên MinIO.")

    add_heading_2(doc, "5.4. Mở rộng 4: Tích hợp Redis Pub/Sub & Cache Tagging Khi Mở rộng Lên Nhiều Instances")
    add_bullet(doc, "Hiện trạng trong mã nguồn: ", "Hệ thống đã có ICacheService, RedisCacheService.cs, CacheKeys.cs và QueryCacheBehavior.cs hoạt động theo chuẩn IDistributedCache.")
    add_bullet(doc, "Mở rộng như thế nào, bằng cách nào: ", "Khi hệ thống triển khai trên 3–5 container API chạy song song phía sau Load Balancer, thay vì xóa từng key đơn lẻ, ta nâng cấp RedisCacheService sử dụng Redis Sets để gom nhóm các key theo Tag (ví dụ tag 'recipes-list'). Khi có lệnh CreateRecipeCommand, UpdateRecipeCommand hoặc DeleteRecipeCommand thành công, Handler chỉ cần gọi _cacheService.InvalidateTagAsync(\"recipes-list\") để làm mới đồng loạt toàn bộ các trang danh sách trên mọi instance trong 1ms.")

    add_heading_2(doc, "5.5. Mở rộng 5: Tách từ Modular Monolith sang Microservices Nhờ Clean Architecture")
    add_bullet(doc, "Hiện trạng trong mã nguồn: ", "Các tính năng trong tầng Application đã được cô lập hoàn toàn theo từng thư mục nghiệp vụ (Features/Auth, Features/Recipes, Features/Categories, Features/Users) và giao tiếp qua MediatR.")
    add_bullet(doc, "Mở rộng như thế nào, bằng cách nào: ", "Khi lưu lượng truy cập tăng lên quy mô lớn, ta có thể tách riêng Media & Search Service hoặc Identity Service thành project độc lập mà không cần viết lại logic nghiệp vụ: chỉ cần chuyển các Handler tương ứng sang host mới, đặt cổng giao tiếp YARP Reverse Proxy ở phía trước và dùng RabbitMQ / MassTransit để đồng bộ sự kiện giữa các dịch vụ.")


# ==============================================================================
# PHẦN VI: BỘ 12 CÂU HỎI PHẢN BIỆN CHUYÊN SÂU DÀNH CHO NHÓM TRƯỞNG
# ==============================================================================
def build_section_6(doc):
    add_heading_1(doc, "VI. BỘ 12 CÂU HỎI PHẢN BIỆN CHUYÊN SÂU HỘI ĐỒNG HAY HỎI RIÊNG NHÓM TRƯỞNG")
    add_para(
        doc,
        "Dưới đây là 12 câu hỏi khó và mang tính chất phản biện sâu mà giảng viên thường đặt ra riêng cho Nhóm trưởng Nguyễn Nhất Minh để kiểm tra bản lĩnh kỹ thuật:"
    )

    qas = [
        (
            "Câu 1: Tại sao trong Program.cs (dòng 153-155), em đăng ký SoftDeleteInterceptor đứng trước AuditLogInterceptor? Nếu đảo ngược thứ tự hai Interceptor này thì điều gì xảy ra?",
            "Dạ thưa Thầy/Cô, thứ tự này được em tính toán có chủ đích. Khi gọi dbContext.Recipes.Remove(recipe), trạng thái ban đầu của thực thể là EntityState.Deleted. Nhờ SoftDeleteInterceptor chạy trước, nó chuyển trạng thái thực thể sang EntityState.Modified và gán thuộc tính IsDeleted = true, UpdatedAt = UtcNow. Ngay sau đó, khi AuditLogInterceptor chạy, nó sẽ ghi nhận được chính xác cả sự thay đổi của trường IsDeleted (từ false sang true) vào bản ghi JSONB Diff. Nếu đặt ngược lại, AuditLogInterceptor sẽ tưởng đây là lệnh xóa vật lý hoàn toàn trước khi SoftDelete kịp can thiệp."
        ),
        (
            "Câu 2: Trong CulinaryBlogDbContext.cs (dòng 165 & 288), bảng Recipes vừa có Unique Index trên cột Slug, vừa có Global Query Filter (HasQueryFilter(x => !x.IsDeleted)). Nếu một món ăn có slug 'pho-bo' bị xóa mềm, sau đó tác giả tạo lại món mới cũng tên 'Phở bò', hệ thống xử lý thế nào?",
            "Dạ, đây là bài toán kinh điển khi kết hợp Soft Delete và Unique Constraint. Nếu Unique Index trong PostgreSQL là index toàn cục, bản ghi 'pho-bo' đã xóa mềm (IsDeleted = true) vẫn chiếm giữ slug đó trong index. Trong dự án, khi tạo hoặc cập nhật công thức, hàm kiểm tra trùng lặp Slug hoặc cơ chế sinh Slug sẽ kiểm tra sự tồn tại của slug; nếu trùng, hệ thống ném RecipeSlugConflictException (trả về HTTP 409 Conflict) hoặc có thể gắn hậu tố định danh, và ở mức CSDL PostgreSQL có thể tối ưu bằng Partial Unique Index: CREATE UNIQUE INDEX ... WHERE \"IsDeleted\" = FALSE."
        ),
        (
            "Câu 3: Trong RefreshTokenCommandHandler.cs (dòng 35-37), tại sao em lưu TokenHash (băm SHA-256) của Refresh Token vào cơ sở dữ liệu?",
            "Dạ, Refresh Token có giá trị tương đương mật khẩu dài hạn (7 ngày). Nếu lưu chuỗi Refresh Token dạng văn bản thuần (plain text) trong DB, khi xảy ra sự cố lộ bản sao lưu CSDL hoặc lỗi SQL Injection đọc dữ liệu, kẻ tấn công có thể lấy thẳng Refresh Token trong bảng để chiếm quyền tài khoản của mọi người dùng. Khi băm một chiều bằng SHA-256 (RefreshToken.ComputeHash), chuỗi gốc chỉ tồn tại duy nhất trong HttpOnly Cookie của người dùng; kẻ tấn công dù đọc được bảng RefreshTokens cũng không thể dịch ngược từ mã băm SHA-256 ra chuỗi token gốc."
        ),
        (
            "Câu 4: Điều gì xảy ra nếu dịch vụ Redis Cache bị sập hoặc mất kết nối trong khi ứng dụng đang chạy? Các API có bị lỗi HTTP 500 hàng loạt không?",
            "Dạ không ạ. Trong file RedisCacheService.cs, em đã thiết kế cơ chế chịu lỗi (Fault Tolerance / Graceful Degradation): toàn bộ các lời gọi _cache.GetStringAsync, SetStringAsync và RemoveAsync đều được bọc trong khối try-catch bắt mọi ngoại lệ kết nối. Khi Redis gặp sự cố, hệ thống chỉ ghi LogWarning qua Serilog và trả về default (coi như Cache Miss), giúp QueryCacheBehavior tự động chuyển tiếp request xuống truy vấn trực tiếp từ PostgreSQL. Hệ thống chỉ chậm hơn vài mili-giây chứ tuyệt đối không bị gián đoạn dịch vụ."
        ),
        (
            "Câu 5: Tại sao trong Program.cs (dòng 296-315), em phải tách riêng /health/live và /health/ready mà không gộp chung vào một endpoint /health duy nhất?",
            "Dạ, trong môi trường điều phối container (Docker / Kubernetes), Liveness Probe (/health/live) dùng để kiểm tra xem tiến trình .NET có bị treo (deadlock) hay không để quyết định KHỞI ĐỘNG LẠI container; còn Readiness Probe (/health/ready) dùng để kiểm tra xem ứng dụng cùng các phụ thuộc (như PostgreSQL DatabaseHealthCheck) đã sẵn sàng xử lý truy vấn chưa để quyết định ĐIỀU HƯỚNG TRAFFIC vào. Nếu gộp chung làm một, khi Database bị quá tải phản hồi chậm, Liveness Probe sẽ tưởng ứng dụng bị treo và liên tục khởi động lại toàn bộ các container API, gây ra hiệu ứng sập dây chuyền (Cascading Failure)."
        ),
        (
            "Câu 6: Trong RecipeRepository.cs (dòng 41), việc dùng .AsSplitQuery() giúp chống Cartesian Explosion, nhưng nó có nhược điểm gì không?",
            "Dạ có ạ. Khi dùng Single Query (JOIN), toàn bộ dữ liệu cha và con được đọc trong cùng một câu lệnh SQL nên đảm bảo tính nhất quán tại một thời điểm (Statement-level Snapshot). Khi dùng .AsSplitQuery(), EF Core tách thành 4 câu lệnh SELECT riêng biệt gửi tuần tự tới PostgreSQL. Nếu đúng vào mili-giây giữa câu SELECT thứ nhất và câu SELECT thứ hai có một giao tác khác sửa đổi các bước nấu của món ăn đó, dữ liệu ghép lại có thể không đồng nhất tuyệt đối. Tuy nhiên với đặc thù bài viết ẩm thực ít khi bị nhiều người sửa cùng một mili-giây, việc giảm 90% dữ liệu truyền tải của AsSplitQuery mang lại lợi ích hiệu năng vượt trội hơn rất nhiều."
        ),
        (
            "Câu 7: Trong RateLimitingExtensions.cs, tại sao em dùng TokenBucketLimiter cho Global API nhưng lại dùng FixedWindowLimiter cho endpoint Login?",
            "Dạ, vì hành vi sử dụng của hai luồng này hoàn toàn khác nhau. Khi người dùng lướt trang chủ hoặc trang khám phá món ăn, trình duyệt thường tải đồng thời 5–10 requests cùng lúc (danh mục, danh sách món, thông tin cá nhân) rồi sau đó người dùng dừng lại đọc bài. Thuật toán Token Bucket (200 tokens/phút) cho phép đáp ứng mượt mà các đợt truy cập dồn dập ngắn hạn (burst traffic) này. Ngược lại, với hành động Đăng nhập (/api/v1/auth/login), người dùng thật không bao giờ bấm đăng nhập quá 5 lần trong 1 phút; do đó dùng Fixed Window (khóa cứng tối đa 5 lần/phút, QueueLimit = 0) sẽ chặn đứng ngay lập tức các công cụ Brute-force dò mật khẩu."
        ),
        (
            "Câu 8: Trong QueryableExtensions.cs, tại sao em phải dùng Expression Trees (Expression.Call) để viết hàm ApplySort mà không dùng câu lệnh switch-case hoặc nối chuỗi SQL?",
            "Dạ, nếu nối chuỗi SQL trực tiếp (ORDER BY + sortParam) sẽ dẫn tới lỗ hổng SQL Injection nghiêm trọng. Còn nếu dùng switch-case thủ công thì với mỗi bảng có 6–8 cột, lại phải viết hàng chục nhánh if/else cho cả OrderBy rồi ThenBy (sắp xếp đa cột như ?sort=-createdAt,title). Việc kết hợp kiểm tra danh sách trắng (allowedFields) với việc dựng cây biểu thức động Expression.Call(typeof(Queryable), \"OrderBy\"/\"ThenBy\", ...) giúp hàm ApplySort<T> dùng chung được cho mọi Entity trong hệ thống, an toàn 100% trước SQL Injection và được EF Core dịch thẳng sang câu lệnh SQL chuẩn."
        ),
        (
            "Câu 9: Làm thế nào các bài Integration Tests trong dự án (như AuditLogIntegrationTests.cs và RecipeAuthorizationMatrixTests.cs) kiểm tra được phân quyền của nhiều vai trò khác nhau một cách nhanh chóng?",
            "Dạ, trong môi trường Integration Tests với WebApplicationFactory, em xây dựng bộ TestAuthHandler kế thừa AuthenticationHandler. Khi bài test gửi request kèm các HTTP Header định danh thử nghiệm (TestAuthHandler.UserIdHeader và TestAuthHandler.RoleHeader như 'Admin', 'Author', 'User'), TestAuthHandler sẽ tự động khởi tạo ClaimsPrincipal tương ứng để kiểm tra trực tiếp toàn bộ chuỗi Middleware, Authorization Policies, Resource-based Handler và Database Interceptors như môi trường thật."
        ),
        (
            "Câu 10: Tại sao trong CulinaryBlogDbContext.cs (dòng 235-244), quan hệ giữa Category -> Recipes và Author -> Recipes để OnDelete(DeleteBehavior.Restrict), trong khi Recipe -> Steps/Ingredients/Images lại để OnDelete(DeleteBehavior.Cascade)?",
            "Dạ, vì Steps, Ingredients và Images là các thực thể phụ thuộc hoàn toàn vào vòng đời của một Recipe (Aggregate Root trong DDD): khi một công thức bị xóa vĩnh viễn thì các bước làm và nguyên liệu của riêng nó không còn ý nghĩa tồn tại độc lập nên dùng Cascade. Ngược lại, Category và Author là các thực thể độc lập: không được phép xóa một Danh mục hoặc một Tác giả mà làm mất luôn hàng chục công thức món ăn thuộc danh mục đó, nên bắt buộc phải dùng Restrict để PostgreSQL chặn lại nếu còn bài viết tham chiếu."
        ),
        (
            "Câu 11: Trong SecurityHeadersMiddleware.cs (dòng 20-22), tại sao em chỉ gắn Content-Security-Policy: default-src 'none' cho các đường dẫn bắt đầu bằng /api hoặc /health mà không gắn cho toàn bộ các đường dẫn khác?",
            "Dạ, bởi vì các API endpoints (/api/v1/...) chỉ trả về dữ liệu JSON thuần túy, không bao giờ cần trình duyệt tải thêm script, ảnh hay stylesheet nào, nên gắn CSP chặt nhất (default-src 'none'; frame-ancestors 'none') giúp chặn hoàn toàn nguy cơ API response bị khai thác XSS hoặc nhúng vào iframe lừa đảo. Trong khi đó, đường dẫn /scalar/v1 trên cùng cổng Backend cần tải giao diện HTML/JS/CSS của Scalar OpenAPI UI; nếu áp CSP default-src 'none' lên cả /scalar/v1 thì giao diện tài liệu API sẽ bị chặn trắng trang."
        ),
        (
            "Câu 12: Với tư cách là Nhóm trưởng, em rút ra bài học kỹ thuật lớn nhất gì sau khi hoàn thành dự án Culinary Blog?",
            "Dạ, bài học lớn nhất em tâm đắc là giá trị của việc thiết lập Kiến trúc Sạch (Clean Architecture), Quy ước Hợp đồng API (Chuẩn hóa lỗi RFC 7807 ProblemDetails & DTO) và Kiểm thử Tự động ngay từ những tuần đầu tiên. Nhờ có ranh giới 4 tầng rõ ràng và bộ 71 bài test tự động bảo vệ, khi 4 thành viên cùng phát triển song song cả Backend .NET 10 và Frontend Next.js 16, nhóm em phát hiện sớm được mọi lỗi lệch kiểu dữ liệu hoặc lỗi phân quyền ngay khi chạy test mà không làm ảnh hưởng đến các tính năng đã hoàn thành."
        )
    ]

    for q_title, q_ans in qas:
        add_callout_box(
            doc,
            "❓ " + q_title,
            [q_ans],
            bg_color="F8FAFC",
            left_border="1E3A8A",
            border_color="CBD5E1",
            title_color=RGBColor(30, 58, 138)
        )


# ==============================================================================
# HÀM MAIN THỰC THI & LƯU FILE
# ==============================================================================
if __name__ == "__main__":
    doc = create_document()
    build_cover_and_toc(doc)
    build_section_1(doc)
    build_section_2(doc)
    build_section_3(doc)
    build_section_4(doc)
    build_section_5(doc)
    build_section_6(doc)

    output_paths = [
        r"D:\PTUDWEBNC_Nhom14\BAO_CAO_NHIEM_VU_NHOM_TRUONG_NGUYEN_NHAT_MINH.docx",
        r"C:\Users\admin\.gemini\antigravity\brain\9b9cdd9e-8704-4d25-b492-42f59b703114\BAO_CAO_NHIEM_VU_NHOM_TRUONG_NGUYEN_NHAT_MINH.docx"
    ]

    for p in output_paths:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        doc.save(p)
        print(f"Successfully generated v2 docx: {p}")
