# -*- coding: utf-8 -*-
"""
Generator v2 (High-Readability & Extended Edition) cho tài liệu Ôn tập & Bảo vệ Cuối kỳ:
- ON_TAP_CAU_HOI_BAO_VE_PTUDWEBNC.docx
- ON_TAP_CAU_HOI_BAO_VE_PTUDWEBNC.pdf (và Cau_Hoi_On_Tap_Va_Tra_Loi_Chi_Tiet.pdf)
Bao gồm:
1. Trang bìa & Hướng dẫn tra cứu nhanh (Ctrl+F Headings, PDF Bookmarks, Mục lục tự động).
2. Mục lục tự động chuẩn Word (TOC) + Bảng Ma trận Tra cứu Cấp tốc 50 câu hỏi (Cheat-Sheet Matrix).
3. Phần I: Tổng quan Kiến trúc & Số liệu Thực tế Dự án Culinary Blog.
4. Phần II: Trả lời 20 Câu hỏi Lý thuyết (Câu 1 - Câu 20 từ file PDF gốc) kèm Hộp Trả lời nhanh 15s & Bảng so sánh.
5. Phần III: Báo cáo & Giải thích Mã nguồn (Câu 1, 2, 3a, 3b-3c, 3d, 3e từ file PDF gốc).
6. Phần IV: Giải quyết Vấn đề & Thiết kế Tính năng Mới (Câu 1 - Câu 9 từ file PDF gốc).
7. Phần V (MỚI): Dự đoán 15 Câu hỏi Khó & Câu hỏi Phản biện Nâng cao Ngoài Đề (kèm Trả lời & Trích dẫn Code).
"""

import json
import os
import docx
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls


def set_cell_shading(cell, color_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=95, bottom=95, left=140, right=140):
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
        header = section.header
        p_head = header.paragraphs[0] if header.paragraphs else header.add_paragraph()
        p_head.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_head = p_head.add_run("Tài liệu Ôn tập & Bảo vệ Cuối kỳ PTUDWEBNC – Nhóm 14 (Dự án Culinary Blog)")
        r_head.font.name = "Times New Roman"
        r_head.font.size = Pt(9.5)
        r_head.font.italic = True
        r_head.font.color.rgb = RGBColor(100, 116, 139)

        footer = section.footer
        p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run_prefix = p.add_run("Cẩm nang Ôn tập Lý thuyết, Giải thích Mã nguồn & Dự đoán Câu hỏi Khó – Nhóm 14   |   Trang ")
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

    for level, size, color_tuple in [
        (1, 15, (154, 52, 18)),
        (2, 13, (30, 58, 138)),
        (3, 12.5, (6, 95, 70))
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
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.color.rgb = RGBColor(30, 58, 138)
    return p


def add_para(doc, text, bold_prefix="", italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=5):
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


def add_bullet(doc, bold_prefix, text):
    lines = str(text).split('\n')
    for idx, line in enumerate(lines):
        line_clean = line.strip()
        if not line_clean and not (idx == 0 and bold_prefix):
            continue
        p = doc.add_paragraph(style='List Bullet' if idx == 0 else 'Normal')
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(3.5 if idx == len(lines) - 1 else 2)
        p.paragraph_format.line_spacing = 1.22
        if idx > 0:
            p.paragraph_format.left_indent = Cm(0.65)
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
            r_t.font.color.rgb = RGBColor(30, 41, 59)


def add_callout_box(doc, title, items, bg_color="ECFDF5", left_border="059669", border_color="A7F3D0", title_color=RGBColor(6, 95, 70)):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_callout_borders(tbl, left_color=left_border, border_color=border_color)
    cell = tbl.cell(0, 0)
    set_cell_shading(cell, bg_color)
    set_cell_margins(cell, top=95, bottom=95, left=150, right=140)

    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(3)
    r_title = p.add_run(title)
    r_title.font.name = 'Times New Roman'
    r_title.font.size = Pt(11.5)
    r_title.font.bold = True
    r_title.font.color.rgb = title_color

    for item in items:
        p_item = cell.add_paragraph()
        p_item.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_item.paragraph_format.space_after = Pt(2)
        p_item.paragraph_format.line_spacing = 1.18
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
    p_spacer.paragraph_format.space_after = Pt(3)


def add_custom_table(doc, headers, rows, header_bg="1E3A8A", title=""):
    if title:
        p_t = doc.add_paragraph()
        p_t.paragraph_format.space_before = Pt(4)
        p_t.paragraph_format.space_after = Pt(3)
        p_t.paragraph_format.keep_with_next = True
        r_t = p_t.add_run("📊 " + title)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(11.5)
        r_t.font.bold = True
        r_t.font.color.rgb = RGBColor(30, 58, 138)

    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, color="CBD5E1", sz="6")

    for c_idx, h_text in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        set_cell_shading(cell, header_bg)
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    for r_idx, row_data in enumerate(rows):
        row_bg = "FFFFFF" if r_idx % 2 == 0 else "F8FAFC"
        for c_idx, cell_value in enumerate(row_data):
            cell = tbl.cell(r_idx + 1, c_idx)
            set_cell_shading(cell, row_bg)
            set_cell_margins(cell, top=70, bottom=70, left=100, right=100)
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
    p_spacer.paragraph_format.space_after = Pt(4)


def add_native_toc(doc):
    p = doc.add_paragraph()
    run = p.add_run()
    fldChar1 = OxmlElement('w:fldChar')
    fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    instrText.text = 'TOC \\o "1-2" \\h \\z \\u'
    fldChar2 = OxmlElement('w:fldChar')
    fldChar2.set(qn('w:fldCharType'), 'separate')
    fldChar3 = OxmlElement('w:fldChar')
    fldChar3.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def render_question_card(doc, heading_text, full_question_text, category_badge, fast_answer_list, comparison_table_dict, detailed_answers, references):
    # 1. Heading 2 để hiển thị trên Mục lục tự động & PDF Bookmarks / Word Navigation Pane
    add_heading_2(doc, heading_text)

    # 2. Khung Đề bài gốc
    tbl_q = doc.add_table(rows=1, cols=1)
    tbl_q.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_callout_borders(tbl_q, left_color="D97706", border_color="FDE68A")
    cell_q = tbl_q.cell(0, 0)
    set_cell_shading(cell_q, "FFFBEB")
    set_cell_margins(cell_q, top=95, bottom=95, left=150, right=140)

    p_badge = cell_q.paragraphs[0]
    p_badge.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_badge.paragraph_format.space_after = Pt(2)
    r_b = p_badge.add_run(f"📌 CHỦ ĐỀ: {category_badge.upper()}")
    r_b.font.name = 'Times New Roman'
    r_b.font.size = Pt(10)
    r_b.font.bold = True
    r_b.font.color.rgb = RGBColor(180, 83, 9)

    for q_line in full_question_text.split('\n'):
        q_clean = q_line.strip()
        if not q_clean:
            continue
        p_q = cell_q.add_paragraph()
        p_q.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_q.paragraph_format.space_after = Pt(2)
        p_q.paragraph_format.line_spacing = 1.2
        r_q = p_q.add_run(q_clean)
        r_q.font.name = 'Times New Roman'
        r_q.font.size = Pt(12.5)
        r_q.font.bold = True
        r_q.font.color.rgb = RGBColor(124, 45, 18)

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(3)

    # 3. Khung Trả lời nhanh 15 giây
    if fast_answer_list:
        add_callout_box(
            doc,
            "⚡ TRẢ LỜI NHANH 15 GIÂY (NÓI NGAY KHI GIẢNG VIÊN HỎI):",
            fast_answer_list,
            bg_color="ECFDF5",
            left_border="059669",
            border_color="A7F3D0",
            title_color=RGBColor(6, 95, 70)
        )

    # 4. Bảng so sánh trực quan (nếu có)
    if comparison_table_dict:
        add_custom_table(
            doc,
            comparison_table_dict["headers"],
            comparison_table_dict["rows"],
            header_bg="1E3A8A",
            title=comparison_table_dict.get("title", "Bảng so sánh & Đối chiếu trực quan")
        )

    # 5. Phân tích chi tiết & Đối chiếu mã nguồn thực tế
    p_dtl = doc.add_paragraph()
    p_dtl.paragraph_format.space_before = Pt(3)
    p_dtl.paragraph_format.space_after = Pt(3)
    p_dtl.paragraph_format.keep_with_next = True
    r_dtl = p_dtl.add_run("🔍 Giải thích chi tiết & Đối chiếu mã nguồn thực tế dự án Culinary Blog:")
    r_dtl.font.name = 'Times New Roman'
    r_dtl.font.size = Pt(12)
    r_dtl.font.bold = True
    r_dtl.font.underline = True
    r_dtl.font.color.rgb = RGBColor(30, 58, 138)

    for item in detailed_answers:
        bold_part = item["bold"]
        text_part = item["text"]
        add_bullet(doc, bold_part, text_part)

    # 6. Khung Tham chiếu Mã nguồn
    if references:
        tbl_ref = doc.add_table(rows=1, cols=1)
        tbl_ref.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_callout_borders(tbl_ref, left_color="2563EB", border_color="BFDBFE")
        cell_ref = tbl_ref.cell(0, 0)
        set_cell_shading(cell_ref, "EFF6FF")
        set_cell_margins(cell_ref, top=75, bottom=75, left=140, right=140)
        for idx, ref_str in enumerate(references):
            p_r = cell_ref.paragraphs[0] if idx == 0 else cell_ref.add_paragraph()
            p_r.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p_r.paragraph_format.space_after = Pt(1.5 if idx < len(references) - 1 else 0)
            r_r = p_r.add_run("📁 " + ref_str)
            r_r.font.name = 'Consolas'
            r_r.font.size = Pt(9.5)
            r_r.font.bold = True
            r_r.font.color.rgb = RGBColor(30, 64, 175)

    p_end = doc.add_paragraph()
    p_end.paragraph_format.space_before = Pt(0)
    p_end.paragraph_format.space_after = Pt(8)

print("Core generator v2 for ON_TAP_CAU_HOI_BAO_VE_PTUDWEBNC initialized.")


# ==============================================================================
# DỮ LIỆU METADATA CHUẨN XÁC 100% CHO 35 CÂU HỎI TRONG ĐỀ PDF GỐC
# ==============================================================================
ACCURATE_META = {
    1: {
        "heading": "Câu 1 (Lý thuyết): Ưu/nhược điểm của Monolithic Architecture & Khi nào chọn cho dự án mới",
        "category": "Kiến trúc Phần mềm & Clean Architecture",
        "fast_answer": [
            "Bản chất: Monolithic Architecture đóng gói toàn bộ các module nghiệp vụ (Auth, Recipes, Categories, Users, Media, AuditLogs) trong 1 tiến trình thực thi duy nhất (CulinaryBlog.API).",
            "Ưu điểm cốt lõi: Dễ phát triển/deploy/debug; gọi hàm nội bộ (in-memory) độ trễ 0ms; đảm bảo giao tác ACID dễ dàng trên 1 CSDL PostgreSQL duy nhất.",
            "Khi nào chọn & Áp dụng tại Culinary Blog: Chọn cho dự án mới, MVP, nhóm 3–8 người cần hoàn thiện nhanh nghiệp vụ. Nhóm thiết kế dạng Modular Monolith kết hợp Clean Architecture 4 tầng để vừa dễ vận hành, vừa sẵn sàng tách Microservices khi cần."
        ],
        "comparison_table": {
            "title": "So sánh Monolithic Architecture và Microservices Architecture",
            "headers": ["Tiêu chí", "Monolithic Architecture", "Microservices Architecture", "Áp dụng tại Culinary Blog"],
            "rows": [
                ["Đóng gói & Triển khai", "1 tiến trình thực thi duy nhất (.NET 10 API)", "Nhiều dịch vụ nhỏ độc lập, cần API Gateway/K8s", "1 tiến trình CulinaryBlog.API (Port 5075)"],
                ["Giao tiếp nội bộ", "Gọi hàm trong RAM (In-memory calls, 0ms)", "Gọi qua mạng (HTTP REST / gRPC / Message Bus)", "MediatR In-process CQRS"],
                ["Quản lý Giao tác", "ACID Transaction đơn giản trên 1 DbContext", "Distributed Transaction phức tạp (Saga / Outbox)", "1 CulinaryBlogDbContext trên PostgreSQL 16"],
                ["Phù hợp với", "Dự án mới, nhóm vừa & nhỏ, cần tốc độ ra mắt", "Hệ thống quy mô cực lớn, nhiều team độc lập", "Modular Monolith + Clean Architecture 4 tầng"]
            ]
        }
    },
    2: {
        "heading": "Câu 2 (Lý thuyết): Dependency Rule trong Clean Architecture & Tại sao Application không import Infrastructure",
        "category": "Kiến trúc Phần mềm & Clean Architecture",
        "fast_answer": [
            "Dependency Rule: Mọi sự phụ thuộc mã nguồn chỉ được hướng từ ngoài vào trong (API/Infrastructure -> Application -> Domain). Tầng trong tuyệt đối không được biết về tầng ngoài.",
            "Tại sao Application không import Infrastructure: Application chứa quy tắc nghiệp vụ (Use Cases), còn Infrastructure chứa chi tiết hạ tầng dễ thay đổi (EF Core, PostgreSQL, Redis, MinIO). Application giao tiếp qua Interface (Dependency Inversion Principle - DIP).",
            "Hậu quả nếu vi phạm: Nghiệp vụ bị khóa cứng (tight coupling) vào CSDL/thư viện ngoại vi; không thể viết Unit Test độc lập bằng Mock; đổi hạ tầng sẽ làm vỡ toàn bộ tầng nghiệp vụ."
        ],
        "comparison_table": {
            "title": "Chiều phụ thuộc giữa 4 tầng trong Solution CulinaryBlog.slnx",
            "headers": ["Tầng (Project)", "Vai trò chính", "Được phép phụ thuộc vào", "Thành phần thực tế trong dự án"],
            "rows": [
                ["1. CulinaryBlog.Domain", "Thực thể & Quy tắc lõi", "Không phụ thuộc ai (Zero Dependency)", "Recipe, Category, ApplicationUser, AuditLog, RefreshToken"],
                ["2. CulinaryBlog.Application", "Use Cases (CQRS)", "Chỉ phụ thuộc Domain", "Commands, Queries, Handlers, DTOs, Validators, Interfaces"],
                ["3. CulinaryBlog.Infrastructure", "Chi tiết hạ tầng kỹ thuật", "Phụ thuộc Application & Domain", "CulinaryBlogDbContext, RecipeRepository, JwtService, Minio, Redis"],
                ["4. CulinaryBlog.API", "Cổng giao tiếp HTTP", "Phụ thuộc Application & Infrastructure", "Program.cs, Minimal API Endpoints, Middlewares, RateLimiting"]
            ]
        }
    },
    3: {
        "heading": "Câu 3 (Lý thuyết): Khi nào dùng PUT và khi nào dùng PATCH trong RESTful API? Ví dụ trong Culinary Blog",
        "category": "Thiết kế RESTful API",
        "fast_answer": [
            "PUT (Full Replacement): Thay thế toàn bộ trạng thái tài nguyên. Có tính Idempotent (gọi N lần kết quả như nhau). Client phải gửi đầy đủ các trường của biểu mẫu cập nhật.",
            "PATCH (Partial Update): Chỉ cập nhật một phần hoặc chuyển đổi trạng thái cụ thể của tài nguyên mà không cần gửi toàn bộ object.",
            "Thực tế trong Culinary Blog: Dùng PUT cho cập nhật toàn bộ công thức (PUT /api/v1/recipes/{id}) hoặc bước nấu/nguyên liệu; dùng PATCH cho đổi trạng thái tài khoản (PATCH /api/v1/users/{id}/status) hoặc phân quyền (PATCH /api/v1/users/{id}/role)."
        ],
        "comparison_table": {
            "title": "Phân biệt PUT và PATCH kèm Endpoint thực tế trong Culinary Blog",
            "headers": ["Tiêu chí", "HTTP PUT", "HTTP PATCH", "Endpoint thực tế trong Culinary Blog"],
            "rows": [
                ["Bản chất thao tác", "Thay thế toàn bộ tài nguyên (Full Update)", "Cập nhật một phần thuộc tính (Partial Update)", "PUT sửa toàn bộ món; PATCH khóa/mở khóa User"],
                ["Dữ liệu gửi lên", "Đầy đủ toàn bộ các trường của DTO", "Chỉ gửi 1–2 trường cần thay đổi", "PUT gửi UpdateRecipeCommand; PATCH gửi { isActive }"],
                ["Tính Idempotent", "Luôn Idempotent (RFC 9110)", "Có thể Idempotent hoặc không (RFC 5789)", "Cả 2 đều được thiết kế an toàn trong dự án"],
                ["Ví dụ trong dự án", "PUT /api/v1/recipes/{id:guid}\nPUT /api/v1/categories/{id:guid}", "PATCH /api/v1/users/{id}/status\nPATCH /api/v1/users/{id}/role", "RecipeEndpoints.cs & UserEndpoints.cs"]
            ]
        }
    },
    4: {
        "heading": "Câu 4 (Lý thuyết): Cursor-based vs Offset-based Pagination – Kỹ thuật dự án sử dụng & Lý do lựa chọn",
        "category": "Thiết kế RESTful API & Hiệu năng CSDL",
        "fast_answer": [
            "Ưu điểm của Cursor-based so với Offset-based: Cursor dùng điều kiện WHERE (Id/CreatedAt > cursor) nhảy thẳng vào B-Tree Index với độ phức tạp O(1) và không bị nhảy/trùng dòng (Data Drift) khi có bài mới chèn vào. Offset dùng SKIP/OFFSET phải quét qua N dòng đầu tiên O(N).",
            "Kỹ thuật Culinary Blog sử dụng: Dự án sử dụng Offset-based Pagination (ApplyPagination với Skip((page - 1) * pageSize).Take(pageSize) trả về PagedResult / PaginatedResult).",
            "Lý do lựa chọn Offset-based: (1) Giao diện cần thanh chuyển trang đánh số 1, 2, 3... N cho phép nhảy trực tiếp tới trang bất kỳ; (2) Cần hiển thị tổng số kết quả (TotalCount) và tổng số trang (TotalPages); (3) Hỗ trợ sắp xếp động đa tiêu chí (?sort=-createdAt,title) và xếp hạng độ khớp Full-Text Search (SearchVector.Rank)."
        ],
        "comparison_table": {
            "title": "So sánh Offset-based Pagination và Cursor-based Pagination",
            "headers": ["Tiêu chí", "Offset-based Pagination (Dự án đang dùng)", "Cursor-based (Keyset) Pagination", "Lý do Culinary Blog chọn Offset-based"],
            "rows": [
                ["Cơ chế SQL", "OFFSET ((page-1)*size) LIMIT size", "WHERE (CreatedAt, Id) < (@cursorDate, @cursorId) LIMIT size", "Dùng Skip/Take trong QueryableExtensions.cs"],
                ["Nhảy trang bất kỳ", "Hỗ trợ nhảy thẳng tới Trang 3, Trang 10", "Không hỗ trợ nhảy trang (chỉ Next/Prev tuần tự)", "Giao diện Pagination.tsx cần nút số trang 1..N"],
                ["Sắp xếp động đa cột", "Rất linh hoạt (?sort=-createdAt,title hoặc FTS Rank)", "Rất khó khi sắp xếp trên cột không duy nhất", "Kết hợp mượt với ApplySort & SearchVector.Rank"],
                ["Hiệu năng khi dữ liệu lớn", "Chậm dần ở các trang rất sâu (Deep page O(N))", "Tốc độ O(1) ổn định ở mọi vị trí trang", "Khắc phục bằng B-Tree Index & giới hạn max PageSize = 50"]
            ]
        }
    },
    5: {
        "heading": "Câu 5 (Lý thuyết): Tại sao DTO quan trọng trong Clean Architecture & Hậu quả nếu trả trực tiếp Entity",
        "category": "Kiến trúc Phần mềm & Bảo mật API",
        "fast_answer": [
            "Vai trò của DTO: Là hợp đồng dữ liệu (Data Contract) tách biệt cấu trúc bảng CSDL nội bộ (Domain Entity) với dữ liệu JSON trả ra cho Client, đồng thời giúp tối ưu câu lệnh SELECT (Projection).",
            "4 Hậu quả nghiêm trọng nếu trả Entity trực tiếp: (1) Lộ dữ liệu nhạy cảm (PasswordHash, SecurityStamp, TokenHash); (2) Lỗi vòng lặp tham chiếu vô tận (Circular Reference: Recipe <-> Steps) làm sập JSON Serializer; (3) Lỗ hổng Over-posting / Mass Assignment; (4) Khớp nối cứng (Tight Coupling) khiến sửa 1 cột DB làm vỡ toàn bộ Frontend.",
            "Thực tế dự án: 100% API trong Culinary Blog đều trả về DTO (RecipeDto, RecipeSummaryDto, CategoryDto, UserProfileDto, AuditLogDto) qua Mapster."
        ]
    },
    6: {
        "heading": "Câu 6 (Lý thuyết): Phân biệt Authentication và Authorization & Ví dụ thực tế trong Culinary Blog",
        "category": "Bảo mật, Xác thực & Phân quyền",
        "fast_answer": [
            "Authentication (Xác thực - AuthN): Trả lời câu hỏi 'Bạn là ai?' (kiểm tra Email/Password hoặc JWT hợp lệ). Thất bại trả về HTTP 401 Unauthorized.",
            "Authorization (Phân quyền - AuthZ): Trả lời câu hỏi 'Bạn được phép làm gì?' (kiểm tra Role hoặc quyền sở hữu AuthorId). Thất bại trả về HTTP 403 Forbidden.",
            "Ví dụ trong Culinary Blog: Chỉ cần Authentication: Xem/cập nhật hồ sơ cá nhân của chính mình (GET/PUT /api/v1/users/me), Đổi mật khẩu, Đăng xuất. Cần cả Authentication + Authorization: Tạo món mới (cần Role Author/Admin), Sửa/Xóa món ăn (cần chính chủ AuthorId hoặc Admin), Quản trị khóa User & xem Audit Logs (cần Role Admin)."
        ],
        "comparison_table": {
            "title": "Phân biệt Authentication vs Authorization kèm Endpoint trong Culinary Blog",
            "headers": ["Tiêu chí", "Authentication (Xác thực)", "Authorization (Phân quyền)", "Ví dụ Endpoint trong Culinary Blog"],
            "rows": [
                ["Câu hỏi cốt lõi", "Bạn là ai? (Verify Identity)", "Bạn có quyền làm gì? (Verify Permission)", "Program.cs: UseAuthentication() -> UseAuthorization()"],
                ["Mã lỗi HTTP khi thất bại", "401 Unauthorized (Chưa đăng nhập / Token hết hạn)", "403 Forbidden (Đã đăng nhập nhưng không đủ quyền)", "Chuẩn hóa tự động trong GlobalExceptionHandler.cs"],
                ["Hành động chỉ cần AuthN", "Mọi user đã đăng nhập hợp lệ đều làm được", "RequireAuthorization() (AuthenticatedUser)", "GET /api/v1/users/me, POST /api/v1/auth/change-password"],
                ["Hành động cần cả AuthZ", "Kiểm tra thêm Role (RBAC) hoặc Chủ sở hữu (Resource)", "AdminOnly, AuthorOrAdmin, OwnerOrAdmin", "PUT /api/v1/recipes/{id}, GET /api/v1/audit-logs"]
            ]
        }
    },
    7: {
        "heading": "Câu 7 (Lý thuyết): Tại sao JWT là Stateless? Ưu và nhược điểm so với Session-based Authentication",
        "category": "Bảo mật, Xác thực & Phân quyền",
        "fast_answer": [
            "Tại sao JWT là Stateless: Toàn bộ thông tin phiên (UserId, Email, Roles, Expiration) được gói ngay trong phần Payload của token và ký bằng HMAC-SHA256. Server không lưu trạng thái phiên trong RAM mà chỉ cần verify chữ ký số trên từng request.",
            "Ưu điểm so với Session-based: Không tốn RAM lưu session trên server; dễ dàng mở rộng ngang (Horizontal Scaling) lên nhiều instances mà không cần Sticky Session; phù hợp cho SPA (Next.js) và Mobile App.",
            "Nhược điểm & Cách dự án khắc phục: Không thể thu hồi (revoke) một JWT đơn lẻ ngay lập tức trước khi nó hết hạn. Dự án khắc phục bằng mô hình Hybrid: Access Token có hạn ngắn kết hợp Refresh Token lưu trong PostgreSQL có cơ chế Token Rotation và Token Theft Detection."
        ],
        "comparison_table": {
            "title": "So sánh Stateless JWT Authentication và Stateful Session-based Authentication",
            "headers": ["Tiêu chí", "Stateless JWT Authentication", "Session-based Authentication", "Giải pháp Hybrid của Culinary Blog"],
            "rows": [
                ["Nơi lưu trạng thái phiên", "Phía Client (bên trong chuỗi Token tự chứa)", "Phía Server (RAM hoặc Session Store DB)", "Access Token Stateless + Refresh Token trong DB"],
                ["Khả năng Scale ngang", "Xuất sắc: Bất kỳ instance nào cũng tự verify được", "Khó hơn: Phải đồng bộ Session Store tập trung", "Scale tự do tầng API .NET 10"],
                ["Chi phí xác thực mỗi request", "0 DB query (chỉ tính toán băm HMAC-SHA256 trên CPU)", "1 lần tra cứu Session ID từ bộ nhớ/DB", "Tốc độ xác thực < 0.1ms"],
                ["Thu hồi phiên tức thì", "Khó thu hồi Access Token khi chưa hết hạn", "Dễ dàng: Xóa Session ID trên Server là xong", "Thu hồi Refresh Token + kiểm tra IsLockedOut"]
            ]
        }
    },
    8: {
        "heading": "Câu 8 (Lý thuyết): Tại sao CORS không phải là biện pháp bảo mật API? Kẻ tấn công bypass CORS khi nào?",
        "category": "Bảo mật Web & API",
        "fast_answer": [
            "Tại sao CORS không phải là bảo mật API: CORS (Cross-Origin Resource Sharing) là cơ chế do TRÌNH DUYỆT (Browser) thực thi nhằm bảo vệ người dùng khỏi việc một trang web lạ đọc trái phép dữ liệu từ origin khác. CORS hoàn toàn không bảo vệ máy chủ API.",
            "Kẻ tấn công có bypass CORS được không: CÓ, cực kỳ dễ dàng khi KHÔNG dùng trình duyệt!",
            "Các trường hợp bypass CORS: Kẻ tấn công dùng công cụ dòng lệnh hoặc script phía server (cURL, Postman, Python requests, Node.js script, Burp Suite, ứng dụng Mobile/Desktop). Các công cụ này không thực thi chính sách CORS của trình duyệt và có thể giả mạo header Origin tùy ý."
        ]
    },
    9: {
        "heading": "Câu 9 (Lý thuyết): Resource-based Authorization là gì? Ví dụ trong Culinary Blog và ngoài thực tế",
        "category": "Bảo mật, Xác thực & Phân quyền",
        "fast_answer": [
            "Khái niệm: Resource-based Authorization là cơ chế phân quyền mà quyết định cho phép hay từ chối phụ thuộc vào dữ liệu của chính bản ghi tài nguyên cụ thể đang bị tác động (ví dụ: kiểm tra xem người gọi có phải là chủ sở hữu AuthorId của bản ghi đó không), nhằm chống lỗ hổng BOLA / IDOR.",
            "Ví dụ trong Culinary Blog: Đầu bếp A và Đầu bếp B cùng có role 'Author'. Khi Đầu bếp A gọi PUT /api/v1/recipes/{id} hoặc DELETE /api/v1/recipes/{id}, RecipeAuthorizationHandler kiểm tra: chỉ khi User là Admin HOẶC recipe.AuthorId == currentUserId thì mới cho phép; nếu A sửa bài của B sẽ bị chặn với HTTP 403 Forbidden.",
            "Ví dụ ngoài thực tế: Trên Google Docs hoặc GitHub, hai người dùng cùng là thành viên thường (Role User), nhưng chỉ người có tên trong danh sách Collaborators/Owner của tài liệu hoặc Repository đó mới có quyền chỉnh sửa hoặc xóa repository đó."
        ]
    },
    10: {
        "heading": "Câu 10 (Lý thuyết): Tại sao cần Repository Pattern phía trên EF Core DbContext (Testability & DIP)?",
        "category": "Kiến trúc Phần mềm & Clean Architecture",
        "fast_answer": [
            "Góc độ Dependency Inversion Principle (DIP): Tầng Application định nghĩa interface IRecipeRepository (không phụ thuộc EF Core), tầng Infrastructure cài đặt RecipeRepository. Nhờ vậy Application hoàn toàn độc lập với công nghệ ORM và CSDL.",
            "Góc độ Testability (Khả năng kiểm thử): Trong Unit Tests, việc mock trực tiếp DbContext và các hàm mở rộng tĩnh của EF Core (Include, AsSplitQuery, FirstOrDefaultAsync) rất phức tạp. Với IRecipeRepository, ta dễ dàng mock các hàm nghiệp vụ (GetBySlugWithDetailsAsync, SlugExistsAsync) chỉ bằng 1 dòng code.",
            "Đóng gói truy vấn phức tạp: Gom toàn bộ các câu query đặc thù của PostgreSQL (như AsSplitQuery, SearchVector GIN Matches, Rank) vào một nơi duy nhất tại Infrastructure."
        ],
        "comparison_table": {
            "title": "So sánh Dùng Repository Pattern vs Gọi trực tiếp DbContext trong Handler",
            "headers": ["Góc độ đánh giá", "Dùng IRecipeRepository (Clean Architecture)", "Gọi trực tiếp DbContext trong Handler", "Lợi ích thực tế trong Culinary Blog"],
            "rows": [
                ["Dependency Inversion", "Application chỉ phụ thuộc Abstraction (Interface)", "Application phụ thuộc chặt vào EF Core / Npgsql", "Giữ tầng Application sạch và độc lập"],
                ["Unit Testability", "Mock interface đơn giản, chạy test trong vài ms", "Phải dựng InMemory/SQLite giả lập tốn thời gian", "24 Unit Tests chạy độc lập cực nhanh"],
                ["Đóng gói Query đặc thù", "Che giấu AsSplitQuery, PlainToTsQuery ở Infrastructure", "Code đặc thù PostgreSQL rải rác khắp Application", "RecipeRepository.cs đóng gói trọn vẹn"]
            ]
        }
    },
    11: {
        "heading": "Câu 11 (Lý thuyết): Unit of Work Pattern giải quyết vấn đề gì mà Repository một mình không làm được?",
        "category": "Kiến trúc Phần mềm & Giao tác CSDL",
        "fast_answer": [
            "Vấn đề của Repository đơn lẻ: Nếu mỗi Repository tự gọi SaveChangesAsync() ngay trong hàm Add/Update của nó, thì khi một Use Case cần thay đổi dữ liệu trên nhiều bảng/nhiều Repository, nếu bước thứ 2 bị lỗi thì bước thứ 1 đã lỡ lưu xuống DB -> gây mất toàn vẹn dữ liệu (Partial Commit).",
            "Giải pháp của Unit of Work (IUnitOfWork): Quản lý biên giới giao tác (Transaction Boundary) chung cho toàn bộ các thay đổi trong một Use Case. Các Repository chỉ thêm/sửa trạng thái thực thể trong bộ nhớ, và cuối cùng chỉ gọi IUnitOfWork.SaveChangesAsync() một lần duy nhất để đảm bảo nguyên lý Atomic (All-or-Nothing).",
            "Ví dụ Use Case trong Culinary Blog: Trong CreateRecipeCommandHandler hoặc DeleteRecipeCommandHandler, hệ thống vừa thao tác trên bảng Recipes, RecipeSteps, RecipeIngredients, vừa tự động kích hoạt AuditLogInterceptor ghi vào bảng AuditLogs, tất cả được commit nguyên tử qua một lệnh _unitOfWork.SaveChangesAsync(ct)."
        ]
    },
    12: {
        "heading": "Câu 12 (Lý thuyết): Giải thích Cartesian Explosion – Bài toán 10 Steps và 15 Ingredients & So sánh AsSplitQuery()",
        "category": "Tối ưu Hiệu năng EF Core & SQL",
        "fast_answer": [
            "Bản chất Cartesian Explosion: Khi dùng .Include() nhiều tập hợp con 1-N (Steps, Ingredients) trên cùng 1 thực thể cha (Recipe), EF Core mặc định gộp thành 1 câu lệnh SQL với nhiều phép LEFT JOIN ngang cấp, khiến số dòng kết quả là tích Descartes của các bảng con.",
            "Tính toán số dòng với 1 Recipe có 10 Steps và 15 Ingredients: KHÔNG dùng AsSplitQuery(): Số dòng SQL trả về = 1 x 10 x 15 = 150 rows (dữ liệu của Recipe bị lặp lại 150 lần, mỗi Step bị lặp lại 15 lần). KHI DÙNG AsSplitQuery(): EF Core tách thành 3 câu SELECT độc lập, tổng số dòng trả về = 1 (Recipe) + 10 (Steps) + 15 (Ingredients) = 26 rows (giảm 82.7% số dòng!).",
            "Áp dụng trong dự án: Đã cấu hình .AsSplitQuery() tại GetByIdWithDetailsAsync và GetBySlugWithDetailsAsync trong RecipeRepository.cs."
        ],
        "comparison_table": {
            "title": "So sánh Kết quả SQL cho 1 Recipe có 10 Steps và 15 Ingredients",
            "headers": ["Tiêu chí so sánh", "Không dùng AsSplitQuery() (Single Query)", "Có dùng AsSplitQuery() (Split Queries)", "Hiệu quả trong Culinary Blog"],
            "rows": [
                ["Cấu trúc câu lệnh SQL", "1 câu SELECT duy nhất với nhiều LEFT JOIN", "3 câu SELECT tách biệt (1 cho Recipe, 1 cho Steps, 1 cho Ingredients)", "Cài đặt tại RecipeRepository.cs dòng 24 & 41"],
                ["Số dòng (Rows) trả về", "1 x 10 x 15 = 150 rows", "1 + 10 + 15 = 26 rows", "Giảm từ 150 dòng xuống 26 dòng (tiết kiệm >82%)"],
                ["Dữ liệu trùng lặp", "Cột Instructions/Description của Recipe lặp lại 150 lần", "Không có bất kỳ cột nào bị nhân bản dư thừa", "Tiết kiệm tối đa băng thông mạng & RAM"],
                ["Trade-off (Đánh đổi)", "1 lần round-trip tới DB, nhất quán trong 1 câu lệnh", "Nhiều câu SELECT nhỏ (nhưng chạy cực nhanh trên kết nối sẵn)", "Tối ưu hoàn hảo cho trang Chi tiết món ăn"]
            ]
        }
    },
    13: {
        "heading": "Câu 13 (Lý thuyết): Khác biệt cốt lõi giữa React Server Components (RSC) và Client Components trong Next.js 16",
        "category": "Kiến trúc Frontend Next.js 16 & React 19",
        "fast_answer": [
            "Khác biệt về Bundle Size: RSC chỉ thực thi trên Server, mã nguồn và thư viện của RSC tốn 0 KB JavaScript gửi xuống trình duyệt. Client Components ('use client') phải đóng gói mã JS gửi xuống trình duyệt để thực hiện Hydration và lắng nghe sự kiện.",
            "Khác biệt về Fetch Data: RSC là hàm async/await chạy trực tiếp trên Server, gọi API nội bộ với độ trễ cực thấp và giữ bí mật hoàn toàn các biến môi trường. Client Components fetch data từ trình duyệt (qua TanStack Query / Axios) hoặc nhận props truyền từ RSC xuống.",
            "Phân chia trong Culinary Blog: Nên là RSC: Các layout khung trang, vùng Hero tĩnh, metadata SEO. Cần 'use client': Các component có tương tác (useState, useEffect, onClick) như CookingModeModal, CreateRecipeWizard, FilterBar, SearchBar, CommentSection, trang Dashboard."
        ],
        "comparison_table": {
            "title": "So sánh React Server Components (RSC) và Client Components ('use client')",
            "headers": ["Tiêu chí", "React Server Components (RSC)", "Client Components ('use client')", "Phân bổ trong Culinary Blog"],
            "rows": [
                ["Tác động tới JS Bundle Size", "0 KB (Không gửi code JS của component xuống browser)", "Tăng kích thước JS bundle (cần tải về để Hydrate)", "Giữ bundle gọn nhẹ, tối ưu tốc độ tải trang"],
                ["Khả năng Fetch Data", "async Component gọi trực tiếp trên Server, bảo mật key", "Dùng TanStack Query (useQuery) hoặc sự kiện người dùng", "Kết hợp SSR layout với TanStack Query caching"],
                ["State, Lifecycle & Browser API", "Không dùng được useState, useEffect, onClick, window", "Dùng đầy đủ Hooks, Event Listeners, Web Audio, WakeLock", "CookingModeModal, SearchBar, CreateRecipeWizard"]
            ]
        }
    },
    14: {
        "heading": "Câu 14 (Lý thuyết): Tại sao Auth.js lưu Session trong HTTP-only Cookie an toàn hơn localStorage & Vấn đề accessToken",
        "category": "Bảo mật Frontend & Quản lý Phiên",
        "fast_answer": [
            "Tại sao HTTP-only Cookie bảo mật hơn localStorage trước XSS: localStorage có thể bị truy cập tự do bởi bất kỳ đoạn mã JavaScript nào qua window.localStorage.getItem(). Nếu trang web dính lỗi XSS, kẻ tấn công lấy cắp toàn bộ token trong 1 dòng lệnh. Ngược lại, cookie gắn cờ HttpOnly bị trình duyệt khóa cứng, không cho phép document.cookie đọc.",
            "Khi accessToken của Backend được đưa vào session của Auth.js (frontend/src/auth.ts dòng 74): Để các Client Components gọi trực tiếp Backend API kèm header Authorization: Bearer <accessToken>, hàm callback session() đã đưa token.accessToken ra đối tượng session phía client.",
            "Sự thay đổi về bề mặt bảo mật: Khi đó, mã JS phía client (hoặc mã độc XSS nếu có) có thể gọi /api/auth/session để đọc được accessToken ngắn hạn (15 phút). Tuy nhiên, refreshToken dài hạn (7 ngày) vẫn được giữ kín 100% bên trong HttpOnly JWE Cookie trên server (dòng 60) và tuyệt đối không lộ ra session client!"
        ],
        "comparison_table": {
            "title": "So sánh Lưu Token trong localStorage vs Auth.js HTTP-only Cookie",
            "headers": ["Tiêu chí bảo mật", "Lưu trực tiếp trong localStorage", "Lưu trong Auth.js HTTP-only Cookie (Dự án dùng)", "Cơ chế thực tế tại frontend/src/auth.ts"],
            "rows": [
                ["Truy cập qua document.cookie / JS", "Đọc tự do 100% bằng JavaScript", "Bị trình duyệt chặn hoàn toàn khỏi document.cookie", "Cookie phiên được mã hóa JWE bằng AUTH_SECRET"],
                ["Mức độ thiệt hại khi bị XSS", "Mất toàn bộ cả Access Token lẫn Refresh Token dài hạn", "Refresh Token trong HttpOnly Cookie an toàn tuyệt đối", "refreshToken chỉ nằm ở callback jwt(), không ra session()"],
                ["Khi đưa accessToken vào session()", "Luôn lộ sẵn trên ổ cứng trình duyệt", "Client đọc được accessToken ngắn hạn qua useSession()", "Hết hạn nhanh (15p) + Refresh Token Rotation bảo vệ"]
            ]
        }
    },
    15: {
        "heading": "Câu 15 (Lý thuyết): Phân biệt Server State, Client State, URL State và Form State & Công cụ tương ứng",
        "category": "Quản lý Trạng thái Frontend (State Management)",
        "fast_answer": [
            "1. Server State (Dữ liệu từ Backend API: danh sách món, danh mục, nhật ký): Dùng TanStack Query v5 vì dữ liệu nằm từ xa, cần caching, deduplication, background refetch và invalidation.",
            "2. Client State (Trạng thái giao diện cục bộ: đóng/mở modal, sidebar, toast, bộ chọn): Dùng Zustand vì cực nhẹ, không cần bọc Context Provider phức tạp, chỉ re-render đúng component subscribe.",
            "3. URL State (Trạng thái bộ lọc tìm kiếm: ?keyword=pho&category=mon-nuoc&page=2): Dùng URL Search Params để người dùng có thể F5 tải lại trang, bấm nút Back/Forward hoặc copy link chia sẻ mà không mất bộ lọc.",
            "4. Form State (Dữ liệu biểu mẫu đang nhập, dirty state, lỗi validation từng ô): Dùng React Hook Form + Zod vì sử dụng uncontrolled inputs giúp gõ phím mượt mà không gây re-render toàn trang và kiểm tra kiểu dữ liệu chặt chẽ."
        ],
        "comparison_table": {
            "title": "Ma trận 4 Loại State và Công cụ triển khai trong Frontend Culinary Blog",
            "headers": ["Loại State", "Đặc điểm cốt lõi", "Công cụ sử dụng", "File triển khai thực tế trong dự án"],
            "rows": [
                ["1. Server State", "Bất đồng bộ từ API, có thể cũ (stale), cần cache", "TanStack Query v5", "hooks/queries/useRecipes.ts, useCategories.ts"],
                ["2. Client State", "Đồng bộ trên RAM trình duyệt, điều khiển UI", "Zustand", "stores/useUIStore.ts, stores/auth-store.ts"],
                ["3. URL State", "Đồng bộ trên thanh địa chỉ, hỗ trợ bookmark/share", "Next.js URL Params", "hooks/search/useRecipeSearch.ts, recipes/page.tsx"],
                ["4. Form State", "Quản lý giá trị ô nhập, trạng thái touched/errors", "React Hook Form + Zod", "recipes/new/CreateRecipeWizard.tsx, login/page.tsx"]
            ]
        }
    },
    16: {
        "heading": "Câu 16 (Lý thuyết): Next.js <Image> với prop sizes, Core Web Vitals & Thay đổi prop priority trong Next.js 16",
        "category": "Tối ưu Hiệu năng Frontend & Core Web Vitals",
        "fast_answer": [
            "Cơ chế chọn ảnh qua sizes prop: Next.js tự sinh bộ srcset gồm nhiều độ rộng ảnh (640w, 750w, 1080w...) định dạng WebP/AVIF. Thuộc tính sizes (ví dụ '(max-width: 768px) 100vw, 33vw') báo cho trình duyệt biết ảnh sẽ chiếm bao nhiêu % màn hình ở từng breakpoint trước khi CSS tải xong, giúp trình duyệt tải đúng file ảnh nhỏ vừa khít màn hình.",
            "Tác động tới Core Web Vitals: Giảm 60–80% dung lượng ảnh tải xuống giúp tăng tốc chỉ số LCP (Largest Contentful Paint < 2.5s); bắt buộc khai báo width/height hoặc fill giúp giữ chỗ khung ảnh, triệt tiêu hiện tượng nhảy bố cục CLS (Cumulative Layout Shift = 0).",
            "Tại sao Next.js 16 thay prop priority bằng loading / fetchPriority / preload: Vì prop 'priority' cũ là một khái niệm đóng gói mơ hồ của riêng Next.js. Việc chuyển sang các thuộc tính chuẩn Web HTML5 gốc (loading='eager'|'lazy', fetchPriority='high', và hàm preload()) giúp lập trình viên kiểm soát chính xác hành vi tải tài nguyên theo đúng chuẩn W3C."
        ]
    },
    17: {
        "heading": "Câu 17 (Lý thuyết): Phân biệt Logging, Metrics và Distributed Tracing & Ứng dụng debug hiệu năng",
        "category": "Observability, Giám sát & Vận hành",
        "fast_answer": [
            "1. Metrics (Số liệu thống kê theo thời gian - Cái gì đang bất thường?): Các con số tổng hợp như Latency p95/p99, Requests/sec (RPS), tỷ lệ lỗi 5xx, % CPU/RAM. Dùng đầu tiên để phát hiện cảnh báo 'API tìm kiếm đang bị chậm'.",
            "2. Distributed Tracing (Truy vết hành trình request - Chậm ở khâu nào?): Theo dõi vòng đời 1 request đi qua các tầng bằng CorrelationId / TraceId và đo thời gian từng chặng (Span): Next.js (10ms) -> API Middleware (2ms) -> Redis (1ms) -> PostgreSQL Query (850ms). Giúp chỉ đích danh nút thắt cổ chai nằm ở câu query DB.",
            "3. Logging (Nhật ký sự kiện chi tiết - Tại sao lại lỗi/chậm?): Ghi lại ngữ cảnh chi tiết dạng Structured JSON qua Serilog (câu lệnh SQL cụ thể, tham số truyền vào, stack trace lỗi) tại đúng CorrelationId đó để sửa code."
        ],
        "comparison_table": {
            "title": "So sánh 3 Trụ cột Observability: Logging, Metrics và Distributed Tracing",
            "headers": ["Trụ cột", "Câu hỏi trả lời", "Dữ liệu thu thập", "Ứng dụng thực tế trong Culinary Blog"],
            "rows": [
                ["1. Metrics", "Hệ thống có đang khỏe không? Đang chậm ở đâu?", "Số liệu tổng hợp (RPS, p99 latency, CPU, Cache Hit %)", "Phát hiện tốc độ phản hồi API vượt ngưỡng"],
                ["2. Distributed Tracing", "1 request mất bao nhiêu ms ở từng tầng/dịch vụ?", "Chuỗi Spans gắn theo TraceId / X-Correlation-ID", "CorrelationIdMiddleware.cs & RequestLoggingMiddleware.cs"],
                ["3. Logging", "Chi tiết sự kiện, tham số và ngoại lệ là gì?", "Bản ghi văn bản có cấu trúc (Structured JSON Logs)", "Serilog + EF Core Command Log + AuditLogs JSONB"]
            ]
        }
    },
    18: {
        "heading": "Câu 18 (Lý thuyết): Tại sao tách biệt /health, /health/live và /health/ready? Hậu quả khi Database bị chậm",
        "category": "Kiến trúc Cloud-Native, Docker & Health Checks",
        "fast_answer": [
            "Phân tách 3 endpoints (Đã cài đặt tại Program.cs dòng 138-140 & 296-315): /health/live (Liveness) chỉ kiểm tra tiến trình .NET tự thân ('self') còn phản hồi hay đã bị treo deadlock; /health/ready (Readiness) chạy DatabaseHealthCheck kiểm tra kết nối PostgreSQL thật sự sẵn sàng xử lý truy vấn; /health tổng hợp toàn bộ.",
            "Tại sao phải tách biệt: Liveness dùng để quyết định KHỞI ĐỘNG LẠI (Restart) container khi app bị treo. Readiness dùng để quyết định TẠM NGƯNG ĐIỀU HƯỚNG TRAFFIC từ Load Balancer vào instance đó cho tới khi DB phục hồi.",
            "Thảm họa nếu chỉ có 1 endpoint /health chung khi Database bị chậm: Khi PostgreSQL bị chậm do tải cao, /health bị timeout và trả về Unhealthy. Bộ điều phối (Docker/K8s) tưởng tiến trình API bị chết nên ra lệnh kill và khởi động lại toàn bộ các container API cùng lúc, gây ra vòng lặp sập dây chuyền (Cascading Restart Loop) làm chết hẳn toàn hệ thống!"
        ],
        "comparison_table": {
            "title": "Phân biệt 3 Endpoints Health Check trong Program.cs (Dòng 296 – 315)",
            "headers": ["Endpoint", "Tag kiểm tra", "Kiểm tra thành phần nào?", "Hành động của Orchestrator khi Fail"],
            "rows": [
                ["GET /health/live", "tag: 'live'", "Chỉ kiểm tra tiến trình API tự thân ('self')", "Khởi động lại (Restart) container bị treo"],
                ["GET /health/ready", "tag: 'ready'", "Chạy DatabaseHealthCheck kết nối tới PostgreSQL", "Tạm rút instance khỏi Load Balancer, KHÔNG restart"],
                ["GET /health", "Tất cả tags", "Tổng hợp cả 'self' và 'database'", "Báo cáo tổng quan trạng thái cho Dashboard giám sát"]
            ]
        }
    },
    19: {
        "heading": "Câu 19 (Lý thuyết): So sánh IMemoryCache và IDistributedCache khi ứng dụng Scale lên 3 Instances",
        "category": "Hệ thống Phân tán & Caching (Redis)",
        "fast_answer": [
            "Khác biệt cốt lõi: IMemoryCache lưu dữ liệu ngay trên RAM cục bộ của từng tiến trình (In-process). IDistributedCache lưu dữ liệu trên cụm máy chủ cache tập trung bên ngoài như Redis (Out-of-process).",
            "Vấn đề của IMemoryCache khi scale lên 3 instances (A, B, C): (1) Bất nhất dữ liệu (Cache Inconsistency): Khi Admin sửa món ăn ở Instance A, chỉ RAM của A được xóa cache, còn Instance B và C vẫn trả về dữ liệu cũ; (2) Lãng phí RAM gấp 3 lần và tỷ lệ Cache Hit giảm xuống chỉ còn 1/3; (3) Mất sạch cache khi restart app.",
            "Cách IDistributedCache (Redis) giải quyết: Cả 3 instances A, B, C cùng đọc/ghi vào một nguồn sự thật duy nhất (Single Source of Truth) là Redis 7. Khi Instance A gọi RemoveAsync xóa cache key, lập tức Instance B và C đều thấy dữ liệu mới 100%."
        ],
        "comparison_table": {
            "title": "So sánh IMemoryCache và IDistributedCache (Redis) trên hệ thống 3 Instances",
            "headers": ["Tiêu chí", "IMemoryCache (Local RAM)", "IDistributedCache (Redis Server - Dự án dùng)", "Thực tế trong Culinary Blog"],
            "rows": [
                ["Vị trí lưu trữ", "RAM riêng của từng container API", "Tập trung trên Redis 7 container (Port 6379)", "RedisCacheService.cs & QueryCacheBehavior.cs"],
                ["Tính nhất quán trên 3 Instances", "Sai lệch dữ liệu (Stale data giữa các máy chủ)", "Đồng bộ tức thì 100% trên mọi instances", "Xóa cache ở 1 nơi có hiệu lực cho toàn hệ thống"],
                ["Tiêu thụ bộ nhớ & Cache Hit", "Nhân bản dữ liệu 3 lần trên RAM 3 máy", "Lưu 1 bản duy nhất, chia sẻ Cache Hit cho cả 3 máy", "Tối ưu tài nguyên cho danh mục & công thức"],
                ["Khi deploy / restart API", "Mất toàn bộ dữ liệu cache", "Dữ liệu cache vẫn tồn tại bền vững trên Redis", "Không bị Cold-start spike xuống PostgreSQL"]
            ]
        }
    },
    20: {
        "heading": "Câu 20 (Lý thuyết): Full-Text Search là gì? Tại sao PostgreSQL dùng 'simple' thay vì 'english' cho 'phở bò'?",
        "category": "Cơ sở Dữ liệu PostgreSQL & Tìm kiếm Toàn văn",
        "fast_answer": [
            "Full-Text Search (FTS) là gì: Là kỹ thuật tìm kiếm văn bản dựa trên việc tách câu thành các từ chuẩn hóa (tokens/lexemes) lưu trong вектор tsvector và lập chỉ mục đảo GIN Index, giúp tìm từ khóa cực nhanh O(1) và xếp hạng độ khớp (Rank) thay vì quét chuỗi ký tự bằng LIKE '%...%'.",
            "Tại sao dùng 'simple' kết hợp unaccent thay vì 'english' cho tiếng Việt: Cấu hình 'english' áp dụng thuật toán cắt hậu tố tiếng Anh (Porter Stemmer: cắt -s, -es, -ing, -ed) và loại bỏ stop-words tiếng Anh, hoàn toàn không hiểu từ đơn âm tiết và dấu thanh tiếng Việt.",
            "So sánh kết quả tokenize cụm từ 'phở bò': Nếu dùng 'english' (không unaccent): giữ nguyên dấu 'phở', 'bò' nên người dùng gõ không dấu 'pho bo' sẽ KHÔNG tìm thấy gì; nếu có từ tiếng Việt vô tình kết thúc bằng 's' hoặc 'e' sau khi bỏ dấu (như 'me', 'ca'), bộ stemmer tiếng Anh có thể cắt sai hoặc coi là stop-word. Khi dùng to_tsvector('simple', unaccent('phở bò')): chuẩn hóa chính xác thành 'bo':2 'pho':1, gõ 'phở bò' hay 'pho bo' đều khớp 100%!"
        ],
        "comparison_table": {
            "title": "So sánh Kết quả Tokenize 'Phở bò' giữa cấu hình 'english' và 'simple' + unaccent",
            "headers": ["Cấu hình PostgreSQL FTS", "Kết quả tsvector với 'Phở bò'", "Khi người dùng tìm không dấu 'pho bo'", "Đánh giá cho tiếng Việt"],
            "rows": [
                ["to_tsvector('english', 'Phở bò')", "'bò':2 'phở':1 (Không bóc dấu, áp dụng Porter Stemmer tiếng Anh)", "KHÔNG TÌM THẤY (vì 'pho' != 'phở')", "Sai lệch, có nguy cơ cắt hỏng đuôi từ hoặc lọc nhầm stop-word"],
                ["to_tsvector('simple', unaccent('Phở bò'))\n(Dự án Culinary Blog sử dụng)", "'bo':2 'pho':1 (Bóc sạch dấu thanh, giữ nguyên hình thái từ đơn)", "KHỚP CHÍNH XÁC 100% (Cả 'phở bò' lẫn 'pho bo' đều khớp)", "Chuẩn xác tuyệt đối, kết hợp GIN Index đạt tốc độ < 10ms"]
            ]
        }
    }
}


ACCURATE_META_PART2_3 = {
    21: {
        "heading": "Câu 1 (Phần II – Mã nguồn): Báo cáo chi tiết phần việc từng thành viên trong nhóm đã làm",
        "category": "Phân công Công việc 4 Thành viên",
        "fast_answer": [
            "1. Nguyễn Nhất Minh (Nhóm trưởng): Kiến trúc Clean Architecture 4 tầng, CSDL PostgreSQL 16 (GIN Index unaccent, xmin Concurrency, AsSplitQuery), JWT Rotation + Theft Detection, Resource-based Auth chống BOLA, Redis Cache, Interceptors (SoftDelete + AuditLog JSONB Diff), 71 Automated Tests & Data Seeder.",
            "2. Nguyễn Trung Hiếu: Nghiệp vụ Vòng đời Công thức (CRUD Recipes, Steps, Ingredients, 6 chỉ số Nutrition), Upload ảnh MinIO S3 (kiểm tra Magic Bytes & Local Fallback), Chế độ nấu ăn Cooking Focus Mode (Web Audio API & Screen Wake Lock).",
            "3. Nguyễn Đoàn Gia Huy: Kiến trúc Frontend Next.js 16.3.5 App Router, Auth.js v5 HttpOnly Cookie, Quản lý State (TanStack Query v5, Zustand, URL Search Params), Giao diện Trang chủ (/), Khám phá (/recipes), Chi tiết (/recipes/[id]), Danh mục (/categories) & Đầu bếp (/authors).",
            "4. Phạm Minh Khải: Phân hệ Quản trị Admin (/dashboard/users phân quyền & khóa tài khoản, /dashboard/categories, /dashboard/logs hiển thị JSONB Diff), Form Tạo/Sửa công thức đa bước (CreateRecipeWizard với React Hook Form + Zod) & Kiểm thử E2E Playwright."
        ]
    },
    22: {
        "heading": "Câu 2 (Phần II – Mã nguồn): Giải thích ý nghĩa và chức năng 8 đoạn mã nguồn cốt lõi của dự án",
        "category": "Giải thích Mã nguồn Thực tế",
        "fast_answer": [
            "Nhóm tổng hợp 8 đoạn mã nguồn trọng tâm nhất để giảng viên chỉ định bất kỳ file nào cũng giải thích được ngay:",
            "(1) JwtService.cs & RefreshTokenCommandHandler.cs (Xác thực JWT + Token Rotation + Theft Detection); (2) RecipeAuthorizationHandler.cs (Chống BOLA/IDOR); (3) CulinaryBlogDbContext.cs & RecipeSearchExtensions.cs (GIN Index unaccent + xmin Concurrency); (4) RecipeRepository.cs (AsSplitQuery + AsNoTracking);",
            "(5) MinioStorageService.cs (Kiểm tra Magic Bytes JPEG/PNG/WebP/AVIF & Local Fallback); (6) AuditLogInterceptor.cs & SoftDeleteInterceptor.cs (Tự động xóa mềm & ghi JSONB Diff); (7) QueryCacheBehavior.cs & RateLimitingExtensions.cs (Redis Cache-Aside & Token Bucket/Fixed Window); (8) auth.ts & CookingModeModal.tsx (HttpOnly Cookie & Web Audio API)."
        ]
    },
    23: {
        "heading": "Câu 3a (Phần II – Thiết kế): Ứng dụng Culinary Blog có bao nhiêu module / tính năng?",
        "category": "Kiến trúc & Phạm vi Chức năng",
        "fast_answer": [
            "Hệ thống hoàn thiện 8 Module chức năng lớn với hơn 40 RESTful API Endpoints và 15 màn hình giao diện:",
            "Module 1: Xác thực & Bảo mật tài khoản (Login, Register, Google OAuth, Refresh Token Rotation, Forgot/Reset/Change Password, Demo 1-Click); Module 2: Quản lý Vòng đời Công thức (CRUD, Publish, Archive, Soft Delete, 6 chỉ số dinh dưỡng); Module 3: Quản lý Bước nấu, Nguyên liệu & Chế độ nấu Cooking Focus Mode;",
            "Module 4: Lưu trữ Đa phương tiện MinIO S3 (Upload kiểm tra Magic Bytes, chọn ảnh chính); Module 5: Tìm kiếm Toàn văn Tiếng Việt (GIN unaccent), Lọc & Sắp xếp động; Module 6: Quản trị Danh mục (12 chuyên mục); Module 7: Quản trị Người dùng & Phân quyền RBAC/Khóa tài khoản; Module 8: Nhật ký Kiểm toán Audit Logs JSONB Diff & Giám sát Health Checks."
        ]
    },
    24: {
        "heading": "Câu 3b & 3c (Phần II – Thiết kế): Những điểm mâu thuẫn trong file SRS và hướng giải quyết của nhóm",
        "category": "Phân tích Đặc tả SRS & Quyết định Kiến trúc",
        "fast_answer": [
            "Mâu thuẫn 1 (Cơ chế lưu phiên Stateless vs Thu hồi phiên tức thì): SRS vừa yêu cầu JWT Stateless không lưu trạng thái trên server, vừa yêu cầu thu hồi phiên ngay khi khóa tài khoản/đổi mật khẩu -> Giải quyết bằng mô hình Hybrid: Access Token ngắn hạn + Refresh Token băm SHA-256 lưu PostgreSQL có Token Rotation & Theft Detection.",
            "Mâu thuẫn 2 (Xóa dữ liệu vs Toàn vẹn kiểm toán Audit Log): SRS mô tả lệnh DELETE xóa công thức nhưng lại yêu cầu truy vết lịch sử và tránh lỗi khóa ngoại -> Giải quyết bằng Xóa mềm (SoftDeleteInterceptor chuyển DELETE thành UPDATE IsDeleted = true + Global Query Filter).",
            "Mâu thuẫn 3 (Định dạng độ khó & trạng thái giữa chuỗi và số): Đồng bộ bằng JsonStringEnumConverter ở tầng API và HasConversion<int>() ở tầng CSDL PostgreSQL. Mâu thuẫn 4 (Ràng buộc xuất bản món ăn): Tách biệt trạng thái Draft (cho phép lưu nháp linh hoạt) và Published (bắt buộc validate đủ nguyên liệu, bước làm)."
        ]
    },
    25: {
        "heading": "Câu 3d (Phần II – Thiết kế): Những điểm / tính năng mới sáng tạo (ngoài SRS) mà nhóm đã xây dựng",
        "category": "Tính năng Sáng tạo & Giá trị Gia tăng",
        "fast_answer": [
            "Nhóm đã chủ động xây dựng thêm 8 tính năng nâng cao vượt ngoài yêu cầu cơ bản của SRS:",
            "1. Chế độ nấu ăn tập trung Cooking Focus Mode (tổng hợp chuông báo bằng Web Audio API & giữ sáng màn hình bằng Screen Wake Lock API); 2. Bảng 6 chỉ số dinh dưỡng chuẩn DDD Value Object (OwnsOne); 3. Hệ thống Audit Log JSONB Diff tự động qua EF Core SaveChangesInterceptor kèm giao diện so sánh trực quan;",
            "4. Kiểm tra chữ ký nhị phân Magic Bytes khi upload ảnh kết hợp Local Storage Fallback; 5. Tiện ích Đăng nhập Demo 1-Click đa vai trò (Admin, Author, User); 6. Trang Danh bạ Đầu bếp & Tác giả (/authors); 7. Tài liệu API tương tác chuẩn OpenAPI 3.1 & Scalar UI (/scalar/v1); 8. Bộ 12 chuyên mục & 55 công thức món ăn Việt Nam thực tế."
        ]
    },
    26: {
        "heading": "Câu 3e (Phần II – Thiết kế): Những tính năng chưa cài đặt hoàn chỉnh và giải thích lý do trung thực",
        "category": "Đánh giá Trung thực & Hướng Hoàn thiện",
        "fast_answer": [
            "Nhóm trình bày thẳng thắn 4 hạng mục đã có nền tảng nhưng chưa mở rộng hết toàn diện để tập trung đảm bảo độ sâu kỹ thuật và 71 bài test 100% Passed cho các phân hệ cốt lõi:",
            "1. Bình luận & Đánh giá sao: Đã có giao diện CommentSection.tsx và CommentDto.cs nhưng hiện đang lưu ở tầng dịch vụ phía Client (commentService.ts), chưa nối bảng xuống PostgreSQL; 2. Yêu thích & Bộ sưu tập: Đã tạo và migrate sẵn 3 bảng RecipeFavorites, RecipeCollections, RecipeCollectionItems trong DbContext nhưng chưa mở hết API endpoints CRUD cho người dùng cuối;",
            "3. Gửi Email SMTP thực tế: Luồng Quên mật khẩu đã hoàn thiện thuật toán token HMAC-SHA256 chống dò quét tài khoản nhưng trả token phục vụ môi trường Dev/Test thay vì kết nối SMTP trả phí bên ngoài; 4. Cắt ảnh tự động đa kích thước: Đã có cột Width/Height nhưng đang dùng bộ tối ưu ảnh của Next.js <Image> thay vì worker ImageSharp chạy ngầm."
        ]
    },
    27: {
        "heading": "Câu 1 (Phần III – Giải quyết vấn đề): Thiết kế tính năng đăng ký nhận thông báo qua Email khi có món mới",
        "category": "Thiết kế Tính năng Mới (System Design)",
        "fast_answer": [
            "Giải pháp kiến trúc: Sử dụng mô hình Bất đồng bộ (Asynchronous Background Queue) kết hợp cơ chế Double Opt-in (Xác nhận email 2 bước) và One-click Unsubscribe.",
            "Các bước cài đặt: (1) Tạo bảng NewsletterSubscribers (Id, Email Unique, IsConfirmed, ConfirmationTokenHash, UnsubscribeTokenHash); (2) Tạo API POST /api/v1/newsletter/subscribe và GET /confirm, /unsubscribe; (3) Khi PublishRecipeCommandHandler chuyển trạng thái món ăn sang Published, đẩy sự kiện RecipePublishedJob vào IBackgroundJobQueue có sẵn trong dự án; (4) Background Worker chia lô (Batch 50 emails/lần) gửi qua SendGrid/MailKit.",
            "Lý do chọn: Tách việc gửi mail ra khỏi luồng HTTP giúp API Publish món ăn vẫn phản hồi trong < 50ms mà không bị treo chờ máy chủ SMTP."
        ]
    },
    28: {
        "heading": "Câu 2 (Phần III – Giải quyết vấn đề): Thiết kế chức năng đặt Banner Quảng cáo có thu phí cho hệ thống tải lớn",
        "category": "Thiết kế Hệ thống Chịu tải Lớn (High-Traffic Design)",
        "fast_answer": [
            "Giải pháp kiến trúc: Tách biệt luồng hiển thị (Ad Serving qua Redis Cache) và luồng ghi nhận lượt xem/click (Write-Behind Buffering qua Redis Atomic Counter HINCRBY) để chịu tải hàng trăm ngàn lượt truy cập/ngày mà không làm nghẽn PostgreSQL.",
            "Các bước cài đặt: (1) Tạo bảng AdCampaigns và AdDailyMetrics trong PostgreSQL; (2) API lấy banner GET /api/v1/ads?slot=HOME_TOP đọc 100% từ Redis Cache (TTL 5 phút); (3) Khi user xem/click banner, gọi lệnh nguyên tử Redis HINCRBY ad:metrics:20261123:<id> impressions 1 (mất 0.2ms, không khóa dòng DB); (4) Background Worker định kỳ mỗi 60 giây gom số đếm từ Redis thực hiện Bulk Upsert xuống PostgreSQL.",
            "Ưu điểm: Chịu tải cực lớn O(1), không bao giờ gây Row Lock Contention trên bảng PostgreSQL."
        ]
    },
    29: {
        "heading": "Câu 3 (Phần III – Giải quyết vấn đề): Thiết kế và triển khai tính năng RSS Feed cho Culinary Blog",
        "category": "Thiết kế Tính năng Mới & Chuẩn Web",
        "fast_answer": [
            "Giải pháp kiến trúc: Xây dựng Endpoint trả về tài liệu XML theo chuẩn RSS 2.0 (application/rss+xml; charset=utf-8), được cache bằng Redis 15 phút và gắn thẻ <link rel='alternate' type='application/rss+xml'> trên Header HTML để trình đọc RSS tự động phát hiện.",
            "Các bước cài đặt: (1) Tạo endpoint GET /api/v1/feed/rss.xml (hoặc Next.js Route Handler app/rss.xml/route.ts); (2) Truy vấn 25 công thức mới nhất có Status == Published với AsNoTracking(); (3) Dùng System.ServiceModel.Syndication (SyndicationFeed) hoặc XML Builder sinh cấu trúc <rss version='2.0'><channel><item>...; (4) Lưu vào Redis Cache và xóa cache khi có bài mới xuất bản."
        ]
    },
    30: {
        "heading": "Câu 4 (Phần III – Giải quyết vấn đề): Bổ sung tính năng Chia sẻ bài viết lên Mạng xã hội (Facebook, Twitter/X, Zalo)",
        "category": "SEO, OpenGraph & Tích hợp Mạng xã hội",
        "fast_answer": [
            "Giải pháp kiến trúc: Kết hợp 2 phần bắt buộc: (1) Render động thẻ Open Graph (og:title, og:description, og:image, og:url) và Twitter Card trên Server bằng hàm generateMetadata của Next.js 16 để bot của Facebook/Zalo thu thập được thẻ preview đẹp mắt; (2) Xây dựng thanh nút bấm SocialShareBar ở Client hỗ trợ Web Share API (navigator.share) trên di động và Share Intent URL trên máy tính.",
            "Lý do bắt buộc dùng SSR generateMetadata: Các bot thu thập dữ liệu (crawler) của Facebook, Zalo, Telegram không chờ thực thi JavaScript phía Client; nếu render thẻ meta ở Client Component thì khi dán link lên Facebook sẽ bị trống ảnh và tiêu đề."
        ]
    },
    31: {
        "heading": "Câu 5 (Phần III – Giải quyết vấn đề): Các bước cho phép người dùng Đánh giá (1–5 sao) công thức món ăn",
        "category": "Thiết kế Tính năng Mới & Toàn vẹn Dữ liệu",
        "fast_answer": [
            "Giải pháp kiến trúc: Tạo bảng RecipeRatings có ràng buộc duy nhất Unique Index (RecipeId, UserId) kết hợp lưu sẵn 2 cột tổng hợp (Denormalized columns: AverageRating, RatingCount) ngay trên bảng Recipes để hiển thị danh sách món ăn không tốn phép tính AVG() trên hàng vạn dòng.",
            "Các bước cài đặt: (1) Tạo bảng RecipeRatings (Id, RecipeId, UserId, Score 1..5 kiểm tra Check Constraint); (2) Tạo endpoint POST /api/v1/recipes/{id:guid}/ratings (yêu cầu đăng nhập); (3) Trong Handler, dùng giao tác thực hiện Upsert điểm đánh giá, tính lại AverageRating và RatingCount của Recipe, lưu xuống DB và xóa cache công thức; (4) Xây dựng component StarRating tương tác trên trang chi tiết món ăn."
        ]
    },
    32: {
        "heading": "Câu 6 (Phần III – Giải quyết vấn đề): Bổ sung Module cho phép người dùng Bình luận một công thức món ăn",
        "category": "Thiết kế Tính năng Mới & Bảo mật Nội dung",
        "fast_answer": [
            "Giải pháp kiến trúc: Thiết kế bảng RecipeComments hỗ trợ trả lời bình luận lồng nhau 2 cấp (qua khóa ngoại tự tham chiếu ParentCommentId - Adjacency List), áp dụng xóa mềm, lọc XSS và giới hạn tốc độ gửi bình luận (Rate Limiting).",
            "Các bước cài đặt: (1) Tạo thực thể RecipeComment và cấu hình EF Core; (2) Tạo các endpoints GET/POST /api/v1/recipes/{id}/comments và DELETE /api/v1/comments/{commentId} (kiểm tra quyền chủ sở hữu bình luận hoặc Admin); (3) Validate độ dài 2–1000 ký tự, làm sạch HTML chống Stored XSS và gắn Rate Limit 10 bình luận/phút; (4) Kết nối component CommentSection.tsx với TanStack Query."
        ]
    },
    33: {
        "heading": "Câu 7 (Phần III – Giải quyết vấn đề): Thiết kế trang Liên hệ và Form gửi thông tin trao đổi với chủ kênh",
        "category": "Thiết kế Tính năng Mới & Chống Spam",
        "fast_answer": [
            "Giải pháp kiến trúc: Xây dựng trang /contact gồm khu vực thông tin tĩnh (SSR) và biểu mẫu gửi liên hệ (React Hook Form + Zod) gửi xuống API POST /api/v1/contacts lưu vào bảng ContactMessages, đẩy thông báo vào IBackgroundJobQueue và tích hợp trang quản trị phản hồi liên hệ trong Admin Dashboard.",
            "Bảo vệ chống Spam cho Form công khai: Kết hợp trường bẫy bot ẩn Honeypot Field (nếu ô ẩn có dữ liệu thì từ chối ngầm) và chính sách Rate Limiting chặt theo IP (tối đa 3 lượt gửi liên hệ / 15 phút trên mỗi IP)."
        ]
    },
    34: {
        "heading": "Câu 8 (Phần III – Giải quyết vấn đề): Các bước bổ sung tính năng Câu hỏi thường gặp (FAQ)",
        "category": "Thiết kế Tính năng Mới & Tối ưu SEO",
        "fast_answer": [
            "Giải pháp kiến trúc: Thiết kế hệ thống FAQ Động (Dynamic CMS-driven FAQ) được quản trị viên quản lý trong Dashboard, được cache trên Redis 60 phút, hiển thị dạng Accordion đóng/mở mượt mà và nhúng cấu trúc dữ liệu chuẩn JSON-LD Schema.org (FAQPage) để lên Google Rich Snippets.",
            "Các bước cài đặt: (1) Tạo bảng FaqItems (Id, Question, Answer, CategoryGroup, OrderIndex, IsPublished); (2) Tạo Query GetPublishedFaqsQuery kế thừa ICacheableQuery (tận dụng ngay QueryCacheBehavior có sẵn); (3) Tạo các API CRUD cho Admin và trang hiển thị /faq có thanh tìm kiếm lọc nhanh."
        ]
    },
    35: {
        "heading": "Câu 9 (Phần III – Giải quyết vấn đề): 5 Rủi ro bảo mật đối với các Form nhập liệu (Liên hệ, Bình luận) & Giải pháp",
        "category": "An toàn Thông tin & Bảo mật Ứng dụng Web",
        "fast_answer": [
            "1. Stored XSS (Chèn mã độc JS vào bình luận): Khắc phục bằng cơ chế tự động HTML-escape của React JSX, lọc đầu vào ở Backend và bật Content-Security-Policy + X-Content-Type-Options: nosniff trong SecurityHeadersMiddleware.cs.",
            "2. Spam, Bot Flooding & DoS: Khắc phục bằng Rate Limiting (FixedWindow / TokenBucket trả về HTTP 429 trong RateLimitingExtensions.cs) kết hợp Honeypot field / CAPTCHA.",
            "3. SQL Injection & Payload Over-size: Khắc phục bằng 100% Parameterized Queries của EF Core LINQ kết hợp giới hạn MaxLength ở cả Zod (Frontend) và FluentValidation (Backend).",
            "4. Giả mạo danh tính (BOLA) & Mass Assignment: Chỉ nhận dữ liệu qua Request DTO hẹp, trích xuất UserId trực tiếp từ JWT Claims trên Server qua ICurrentUserService.",
            "5. Tấn công CSRF: Xác thực API qua custom header Authorization: Bearer <JWT>, cấu hình CORS whitelist Origin chặt chẽ và cookie SameSite=Lax."
        ],
        "comparison_table": {
            "title": "Tổng hợp 5 Rủi ro Bảo mật trên Form Nhập liệu và Cơ chế Phòng vệ trong Culinary Blog",
            "headers": ["Rủi ro bảo mật", "Kịch bản tấn công", "Cơ chế phòng vệ đã triển khai trong dự án"],
            "rows": [
                ["1. Stored XSS", "Chèn <script> hoặc <img onerror=...> vào ô bình luận", "React JSX Auto-Escape + SecurityHeadersMiddleware (CSP, nosniff)"],
                ["2. Spam & DoS Flooding", "Bot gửi hàng ngàn form liên hệ/bình luận mỗi phút", "RateLimitingExtensions.cs (HTTP 429) + Honeypot input ẩn"],
                ["3. SQL Injection (SQLi)", "Nhập chuỗi ' OR 1=1; DROP TABLE... vào form", "100% EF Core Parameterized LINQ Queries + FluentValidation MaxLength"],
                ["4. Mass Assignment / BOLA", "Tự chèn isApproved: true hoặc giả mạo UserId người khác", "Dùng Command DTO tách biệt + Lấy UserId từ JWT Claim (ICurrentUserService)"],
                ["5. Tấn công CSRF", "Web độc hại kích hoạt gửi form ngầm bằng phiên nạn nhân", "Header Authorization: Bearer JWT + CORS Origin Whitelist + SameSite Cookie"]
            ]
        }
    }
}


# ==============================================================================
# PHẦN V (MỚI): DỰ ĐOÁN 15 CÂU HỎI KHÓ & CÂU HỎI PHẢN BIỆN NÂNG CAO NGOÀI ĐỀ
# ==============================================================================
EXTRA_15_HARD_QUESTIONS = [
    {
        "id": 36,
        "heading": "Câu 36 (Dự đoán nâng cao 1): Tại sao trong Program.cs, SoftDeleteInterceptor phải đăng ký trước AuditLogInterceptor?",
        "question": "Câu 1 (Mở rộng – EF Core Interceptors): Trong file Program.cs (dòng 153–155), nhóm đăng ký 2 bộ chặn theo thứ tự: options.AddInterceptors(SoftDeleteInterceptor, AuditLogInterceptor). Tại sao thứ tự này lại quan trọng? Điều gì sẽ xảy ra nếu đảo ngược thứ tự đăng ký hai Interceptor này?",
        "category": "Kiến trúc EF Core 10 & Kiểm toán Dữ liệu",
        "fast_answer": [
            "Nguyên lý thực thi: EF Core thực thi các SaveChangesInterceptor theo đúng thứ tự tuần tự mà chúng được đăng ký vào DbContextOptions.",
            "Khi SoftDeleteInterceptor chạy trước: Nó bắt các thực thể đang có trạng thái EntityState.Deleted, đổi trạng thái sang EntityState.Modified và gán thuộc tính IsDeleted = true, UpdatedAt = UtcNow. Ngay sau đó, khi AuditLogInterceptor chạy, nó thấy thực thể đã chuyển trạng thái và ghi nhận được chính xác cặp giá trị thay đổi vào JSONB Diff (OldValues vs NewValues).",
            "Hậu quả nếu đảo ngược: Nếu AuditLogInterceptor chạy trước khi SoftDeleteInterceptor can thiệp, nó sẽ ghi nhận nhầm đây là thao tác xóa vật lý (Hard Delete - mất toàn bộ bản ghi), không phản ánh đúng bản chất xóa mềm trong CSDL."
        ],
        "comparison_table": {
            "title": "So sánh Thứ tự Thực thi giữa SoftDeleteInterceptor và AuditLogInterceptor",
            "headers": ["Bước thực thi", "SoftDelete chạy trước (Dự án đang dùng)", "AuditLog chạy trước (Sai thứ tự)"],
            "rows": [
                ["1. Gọi db.Recipes.Remove(entity)", "entry.State ban đầu = EntityState.Deleted", "entry.State ban đầu = EntityState.Deleted"],
                ["2. Interceptor thứ nhất chạy", "SoftDelete đổi State -> Modified, gán IsDeleted = true", "AuditLog ghi log toàn bộ thực thể bị xóa cứng"],
                ["3. Interceptor thứ hai chạy", "AuditLog đọc ChangeTracker, ghi nhận chính xác Diff cập nhật", "SoftDelete mới đổi State -> Modified (lệch với bản ghi Audit)"]
            ]
        },
        "answers": [
            {"bold": "Cơ chế chuyển đổi trạng thái trong SoftDeleteInterceptor: ", "text": "Khi một Command Handler gọi _recipeRepository.Remove(recipe) và _unitOfWork.SaveChangesAsync(), EF Core đánh dấu thực thể đó là EntityState.Deleted. Trong SoftDeleteInterceptor.ApplySoftDelete(), hệ thống lọc tất cả các entry có State == EntityState.Deleted và có chứa thuộc tính IsDeleted, sau đó chuyển entry.State = EntityState.Modified và gán CurrentValue của IsDeleted = true."},
            {"bold": "Sự phối hợp đồng bộ với AuditLogInterceptor: ", "text": "Ngay sau khi SoftDeleteInterceptor hoàn tất biến đổi trên ChangeTracker, AuditLogInterceptor.AddAuditLogs() được gọi trong cùng vòng đời SavingChangesAsync. Nó gọi context.ChangeTracker.DetectChanges(), phát hiện chính xác các thuộc tính vừa được sửa đổi (IsDeleted, UpdatedAt) và đóng gói thành bản ghi AuditLog lưu xuống bảng AuditLogs trong cùng một giao tác ACID."}
        ],
        "references": [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Program.cs – Dòng 153-155]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/Interceptors/SoftDeleteInterceptor.cs – Dòng 29-55]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/Interceptors/AuditLogInterceptor.cs – Dòng 44-90]"
        ]
    },
    {
        "id": 37,
        "heading": "Câu 37 (Dự đoán nâng cao 2): Cơ chế Optimistic Concurrency với cột xmin của PostgreSQL hoạt động ra sao khi 2 người cùng bấm Lưu?",
        "question": "Câu 2 (Mở rộng – Concurrency Control): Giải thích sự khác biệt giữa Optimistic Concurrency và Pessimistic Concurrency. Trong dự án Culinary Blog, cột hệ thống xmin của PostgreSQL được cấu hình như thế nào để phát hiện xung đột khi 2 người cùng chỉnh sửa một công thức? Luồng xử lý lỗi trả về HTTP 409 diễn ra ra sao?",
        "category": "Quản lý Giao tác & Đồng thời (Concurrency)",
        "fast_answer": [
            "Optimistic vs Pessimistic: Pessimistic Lock khóa cứng dòng dữ liệu ngay khi đọc (SELECT ... FOR UPDATE), gây nghẽn kết nối. Optimistic Concurrency không khóa khi đọc, mà kiểm tra mã phiên bản (RowVersion) lúc thực hiện lệnh UPDATE.",
            "Cơ chế xmin của PostgreSQL trong dự án: Trong CulinaryBlogDbContext.cs (dòng 143, 217, 294), thuộc tính uint RowVersion được cấu hình .IsRowVersion(). Npgsql tự động ánh xạ nó vào cột hệ thống ẩn xmin (lưu Transaction ID 32-bit của lần cập nhật gần nhất).",
            "Luồng bắt lỗi xung đột: Khi UPDATE, EF Core gắn điều kiện WHERE \"Id\" = @p0 AND xmin = @p1. Nếu người khác đã lưu trước, xmin trong DB đã đổi -> lệnh UPDATE tác động 0 dòng -> EF Core ném DbUpdateConcurrencyException -> Handler/Middleware bắt lại và trả về HTTP 409 Conflict (ProblemDetails)."
        ],
        "comparison_table": {
            "title": "So sánh Optimistic Concurrency (xmin) và Pessimistic Locking",
            "headers": ["Tiêu chí", "Optimistic Concurrency (Dự án dùng xmin)", "Pessimistic Concurrency (SELECT FOR UPDATE)"],
            "rows": [
                ["Khóa dữ liệu khi Đọc", "Không khóa (Cho phép hàng ngàn người đọc/mở form cùng lúc)", "Khóa cứng dòng dữ liệu cho tới khi đóng transaction"],
                ["Cơ chế phát hiện xung đột", "So sánh WHERE Id = @id AND xmin = @oldXmin lúc UPDATE", "Chặn các giao tác khác ngay từ lúc bắt đầu"],
                ["Hiệu năng hệ thống Web", "Rất cao, không bao giờ gây Deadlock kết nối HTTP", "Thấp, dễ gây nghẽn Connection Pool khi tải cao"],
                ["Phản hồi khi xảy ra xung đột", "Ném DbUpdateConcurrencyException -> HTTP 409 Conflict", "Bắt giao tác sau phải chờ (Block) hoặc Timeout"]
            ]
        },
        "answers": [
            {"bold": "Tại sao PostgreSQL dùng cột hệ thống xmin thay vì kiểu byte[] rowversion như SQL Server: ", "text": "Trong SQL Server có kiểu dữ liệu timestamp/rowversion 8-byte riêng, nhưng trong PostgreSQL, mọi bảng đều có sẵn cột hệ thống ẩn xmin lưu mã định danh giao tác (Transaction ID - kiểu xid / uint) vừa tạo hoặc sửa dòng đó. Khi cấu hình entity.Property(x => x.RowVersion).IsRowVersion(), Npgsql tận dụng trực tiếp cột xmin này mà không tốn thêm dung lượng lưu trữ cột mới."},
            {"bold": "Minh họa câu lệnh SQL thực tế sinh ra trong dự án: ", "text": "Khi cập nhật món ăn, EF Core sinh câu lệnh: UPDATE \"Recipes\" SET \"Title\" = @p0, ... WHERE \"Id\" = @p1 AND xmin = @p2 RETURNING xmin, \"SearchVector\". Nếu xmin hiện tại trong bảng khác @p2, không có dòng nào được cập nhật và ngoại lệ xung đột được kích hoạt ngay lập tức."}
        ],
        "references": [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/CulinaryBlogDbContext.cs – Dòng 143, 217, 294]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Application/Common/Exceptions/ConcurrencyConflictException.cs]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Infrastructure/GlobalExceptionHandler.cs]"
        ]
    },
    {
        "id": 38,
        "heading": "Câu 38 (Dự đoán nâng cao 3): Phân tích cơ chế Token Rotation & Token Theft Detection trong RefreshTokenCommandHandler.cs",
        "question": "Câu 3 (Mở rộng – Bảo mật Xác thực): Nếu kẻ tấn công đánh cắp được một Refresh Token cũ đã từng được sử dụng của người dùng và gửi lên endpoint /api/v1/auth/refresh, hệ thống Culinary Blog sẽ phản ứng như thế nào? Tại sao dự án lại lưu mã băm SHA-256 (TokenHash) của Refresh Token trong cơ sở dữ liệu?",
        "category": "Bảo mật Xác thực Nâng cao (OWASP)",
        "fast_answer": [
            "Cơ chế Token Rotation (FR-SEC-002): Mỗi Refresh Token chỉ có hiệu lực sử dụng đúng 1 lần duy nhất. Ngay khi dùng để đổi cặp token mới, token cũ bị đánh dấu token.IsUsed = true và ghi nhận token.ReplacedByTokenHash.",
            "Cơ chế Token Theft Detection (FR-SEC-004): Trong RefreshTokenCommandHandler.cs (dòng 46–61), nếu một token gửi lên có token.IsUsed == true hoặc token.IsRevoked == true, hệ thống lập tức kết luận đã xảy ra hành vi đánh cắp/phát lại token (Replay Attack). Ngay lập tức, hệ thống truy vấn TẤT CẢ các Refresh Token chưa thu hồi của UserId đó, gán compromised.IsRevoked = true, lưu xuống DB và từ chối truy cập!",
            "Tại sao lưu TokenHash (SHA-256): Giống như mật khẩu, nếu DB bị lộ bản backup hoặc bị đọc trộm (Read-only SQL leak), kẻ tấn công chỉ thấy chuỗi băm SHA-256 một chiều chứ không thể lấy được chuỗi Refresh Token gốc để mạo danh người dùng."
        ],
        "answers": [
            {"bold": "Kịch bản bảo vệ người dùng khi bị lộ Refresh Token: ", "text": "Giả sử người dùng thật và kẻ tấn công cùng giữ một Refresh Token R1. Nếu kẻ tấn công dùng R1 trước để lấy R2, thì lát sau khi người dùng thật gửi R1 lên, hệ thống thấy R1.IsUsed == true -> Kích hoạt Token Theft Detection, hủy toàn bộ các token (kể cả R2 mà hacker vừa lấy được!), đẩy cả hai ra trang đăng nhập. Ngược lại, nếu người dùng thật đã đổi R1 sang R2 trước, khi hacker mang R1 lên dùng cũng sẽ kích hoạt hủy toàn bộ phiên của tài khoản đó."},
            {"bold": "Kiểm tra đồng thời trạng thái khóa tài khoản (user.IsLockedOut): ", "text": "Tại dòng 81–86 của RefreshTokenCommandHandler.cs, trước khi cấp token mới, hệ thống kiểm tra if (user.IsLockedOut). Nếu Admin vừa khóa tài khoản trên Dashboard, token lập tức bị thu hồi và ném ForbiddenAccessException (HTTP 403)."}
        ],
        "references": [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Application/Features/Auth/Commands/RefreshTokens/RefreshTokenCommandHandler.cs – Dòng 32-105]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Domain/Entities/RefreshToken.cs]"
        ]
    },
    {
        "id": 39,
        "heading": "Câu 39 (Dự đoán nâng cao 4): Hệ thống chống giả mạo file ảnh bằng Magic Bytes trong MinioStorageService.cs như thế nào?",
        "question": "Câu 4 (Mở rộng – Bảo mật Upload File): Nếu kẻ tấn công đổi tên một file mã độc thực thi (shell.php hoặc malware.exe) thành mon-an.jpg và sửa HTTP Header Content-Type thành image/jpeg để upload lên hệ thống, Culinary Blog ngăn chặn cuộc tấn công này bằng cơ chế nào và ở đâu?",
        "category": "Bảo mật Tệp tải lên (File Upload Security)",
        "fast_answer": [
            "Tại sao kiểm tra đuôi file (.jpg) và Content-Type header là chưa đủ: Cả tên file lẫn HTTP Header Content-Type đều do phía Client tự gửi lên nên kẻ tấn công có thể sửa đổi tùy ý bằng Burp Suite hoặc cURL.",
            "Cơ chế kiểm tra 3 lớp trong MinioStorageService.cs: (1) Kiểm tra dung lượng <= 5MB và Content-Type nằm trong whitelist (image/jpeg, image/png, image/webp, image/avif); (2) Đọc mảng byte nhị phân đầu tiên của nội dung file thực tế và kiểm tra Magic Bytes (File Signature) trong hàm ValidateMagicBytes (dòng 292–358); (3) Đặt lại tên file hoàn toàn mới bằng GUID ngẫu nhiên (${folder}/{Guid.NewGuid():N}{ext}) trước khi đẩy lên MinIO S3.",
            "Dấu hiệu Magic Bytes thực tế trong code: JPEG bắt buộc 3 byte đầu là [0xFF, 0xD8, 0xFF]; PNG bắt buộc 8 byte đầu là [0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A]; WebP kiểm tra header 'RIFF' và 'WEBP'; AVIF kiểm tra box 'ftyp' và brand 'avif'."
        ],
        "comparison_table": {
            "title": "Bảng Đối chiếu Chữ ký Nhị phân (Magic Bytes) trong MinioStorageService.cs",
            "headers": ["Định dạng ảnh", "Hàm kiểm tra trong code", "Chuỗi Byte đầu tiên bắt buộc (Hex / ASCII)"],
            "rows": [
                ["image/jpeg", "IsJpeg(byte[] signature) (Dòng 314)", "0xFF, 0xD8, 0xFF (3 bytes đầu tiên)"],
                ["image/png", "IsPng(byte[] signature) (Dòng 322)", "0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A (8 bytes)"],
                ["image/webp", "IsWebp(byte[] signature) (Dòng 330)", "Bytes 0..3 == 'RIFF' và Bytes 8..11 == 'WEBP' (12 bytes)"],
                ["image/avif", "IsAvif(byte[] signature) (Dòng 343)", "Bytes 4..7 == 'ftyp' và Bytes 8..11 thuộc {'avif', 'avis', 'mif1', 'msf1'}"]
            ]
        },
        "answers": [
            {"bold": "Chống Path Traversal & Thực thi mã từ tên file gốc: ", "text": "Tại dòng 70–73 của MinioStorageService.cs, hệ thống không dùng tên file gốc của người dùng để lưu trữ mà sinh khóa đối tượng mới bằng Guid.NewGuid():N kèm phần mở rộng chuẩn hóa, loại bỏ hoàn toàn nguy cơ tấn công Directory Traversal (../../)."}
        ],
        "references": [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Storage/MinioStorageService.cs – Dòng 53-111 & 257-358]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Application/Features/Recipes/Images/Validators/UploadRecipeImageCommandValidator.cs]"
        ]
    },
    {
        "id": 40,
        "heading": "Câu 40 (Dự đoán nâng cao 5): Cách xây dựng Sắp xếp động đa cột (?sort=-createdAt,title) bằng Expression Trees chống SQL Injection",
        "question": "Câu 5 (Mở rộng – LINQ & Expression Trees): Khi xây dựng API danh sách công thức hỗ trợ sắp xếp động trên nhiều trường theo cú pháp RESTful (ví dụ ?sort=-createdAt,title), tại sao không được nối chuỗi SQL trực tiếp? Hãy giải thích cách hàm ApplySort<T> trong QueryableExtensions.cs hoạt động.",
        "category": "Kỹ thuật Lập trình .NET Nâng cao & Bảo mật",
        "fast_answer": [
            "Tại sao không nối chuỗi SQL: Nối chuỗi trực tiếp (" + '"ORDER BY " + sortParam' + ") tạo ra lỗ hổng SQL Injection cực kỳ nguy hiểm vì EF Core không thể tham số hóa (parameterize) tên cột trong mệnh đề ORDER BY.",
            "Cơ chế 3 bước của QueryableExtensions.ApplySort<T> (Dòng 29–108): (1) Tách chuỗi theo dấu phẩy, nhận diện dấu '-' ở đầu làm cờ giảm dần (isDescending); (2) Kiểm tra tên trường với danh sách trắng (allowedFields) và bảng thuộc tính Reflection của Entity T (nếu sai ném UnsupportedSortFieldException -> HTTP 400); (3) Dựng cây biểu thức động Expression.Lambda(Expression.MakeMemberAccess(param, prop), param) và gọi động Queryable.OrderBy / OrderByDescending cho cột đầu, ThenBy / ThenByDescending cho các cột sau.",
            "Ưu điểm vượt trội: Dùng chung cho mọi Entity, không bị lỗi boxing kiểu dữ liệu (DateTime, int, string), và được EF Core dịch 100% thành câu SQL ORDER BY an toàn."
        ],
        "answers": [
            {"bold": "Kiểm thử tự động cho ngoại lệ sắp xếp: ", "text": "Dự án có riêng file Unit Test UnsupportedSortFieldExceptionTests.cs kiểm tra việc ném và định dạng thông báo lỗi chuẩn RFC 7807 khi người dùng truyền trường sắp xếp không được phép."}
        ],
        "references": [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Application/Common/Extensions/QueryableExtensions.cs – Dòng 29-119]",
            "[Tham chiếu: culinary-blog/src/backend/tests/CulinaryBlog.UnitTests/Sorting/UnsupportedSortFieldExceptionTests.cs]"
        ]
    },
    {
        "id": 41,
        "heading": "Câu 41 (Dự đoán nâng cao 6): Chống Account Enumeration và Timing Attack trong chức năng Quên mật khẩu",
        "question": "Câu 6 (Mở rộng – Bảo mật Xác thực): Lỗ hổng Account Enumeration (Dò quét tài khoản) trong chức năng Quên mật khẩu là gì? Dự án Culinary Blog đã thiết kế ForgotPasswordCommandHandler.cs và PasswordResetTokenService.cs như thế nào để đảm bảo an toàn?",
        "category": "Bảo mật Ứng dụng Web (OWASP)",
        "fast_answer": [
            "Khái niệm Account Enumeration: Là lỗ hổng xảy ra khi API Quên mật khẩu trả về thông báo khác nhau giữa email có tồn tại ('Đã gửi link khôi phục') và email không tồn tại ('Email này chưa đăng ký' hoặc mã HTTP 404). Kẻ tấn công lợi dụng sự khác biệt này để quét danh sách hàng vạn email xem ai đang có tài khoản trên hệ thống.",
            "Cách dự án phòng chống trong ForgotPasswordCommandHandler.cs: Dù email người dùng nhập vào có tồn tại trong bảng AspNetUsers hay không, hoặc tài khoản đang bị khóa, API vẫn luôn trả về cùng một mã trạng thái HTTP 200 OK với cùng một thông điệp chung ('Nếu email tồn tại trong hệ thống, hướng dẫn đặt lại mật khẩu đã được xử lý').",
            "Bảo mật Token khôi phục trong PasswordResetTokenService.cs: Token khôi phục được ký và kiểm tra bằng chữ ký mật mã HMAC-SHA256 kèm thời gian hết hạn ngắn, đảm bảo không thể làm giả."
        ],
        "answers": [
            {"bold": "Kết hợp với Rate Limiting ở tầng Endpoint: ", "text": "Endpoint quên mật khẩu và đăng nhập được bảo vệ bởi chính sách giới hạn tần suất (RateLimitingExtensions.cs), ngăn chặn việc gửi hàng loạt yêu cầu dò quét tự động."}
        ],
        "references": [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Application/Features/Auth/Commands/ForgotPassword/ForgotPasswordCommandHandler.cs]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Services/PasswordResetTokenService.cs]"
        ]
    },
    {
        "answers": [
            {"bold": "Tại sao tách riêng /api và /health khỏi /scalar/v1: ", "text": "Trong SecurityHeadersMiddleware.cs (dòng 19–22), biến isApiRequest kiểm tra path.StartsWith(\"/api\") || path.Equals(\"/health\"). Nhờ vậy, các JSON response của API được bảo vệ bởi chính sách CSP nghiêm ngặt nhất (default-src 'none'), trong khi trang tài liệu tương tác /scalar/v1 vẫn tải được giao diện web bình thường."},
            {"bold": "Cơ chế gắn Header qua context.Response.OnStarting: ", "text": "Middleware đăng ký callback vào sự kiện Response.OnStarting (dòng 25) để đảm bảo các security headers luôn được đính kèm ngay trước khi byte đầu tiên của HTTP Response được gửi về trình duyệt, kể cả khi request thành công hay gặp lỗi."}
        ],
        "id": 42,
        "heading": "Câu 42 (Dự đoán nâng cao 7): Phân tích 4 HTTP Security Headers trong SecurityHeadersMiddleware.cs",
        "question": "Câu 7 (Mở rộng – Bảo mật HTTP): Trong file SecurityHeadersMiddleware.cs, nhóm đã gắn 4 HTTP Response Headers gồm: X-Content-Type-Options, X-Frame-Options, Referrer-Policy và Content-Security-Policy. Hãy giải thích từng header này chống lại cuộc tấn công nào và tại sao middleware chỉ áp dụng cho đường dẫn /api và /health?",
        "category": "Bảo mật HTTP & Middleware Pipeline",
        "fast_answer": [
            "1. X-Content-Type-Options: nosniff -> Chống tấn công MIME-Sniffing (ngăn trình duyệt tự ý đoán và thực thi một file text/json hoặc ảnh bị chèn mã như một file script JavaScript).",
            "2. X-Frame-Options: DENY -> Chống tấn công Clickjacking (cấm mọi trang web bên ngoài nhúng response của hệ thống vào thẻ <iframe> ẩn để lừa người dùng click).",
            "3. Referrer-Policy: no-referrer -> Bảo vệ quyền riêng tư, không gửi URL nguồn (có thể chứa tham số nhạy cảm) trong header Referer khi chuyển hướng.",
            "4. Content-Security-Policy: default-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'none' -> Khóa chặt hoàn toàn việc tải/thực thi tài nguyên ngoại lai trên response API. Chỉ áp dụng cho /api và /health để không làm chặn các file JS/CSS của giao diện tài liệu Scalar UI tại đường dẫn /scalar/v1!"
        ],
        "references": [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Middlewares/SecurityHeadersMiddleware.cs – Dòng 16-50]"
        ]
    },
    {
        "answers": [
            {"bold": "Cơ chế phân vùng theo người dùng và IP (PartitionedRateLimiter): ", "text": "Trong RateLimitingExtensions.cs, hàm GetClientKey ưu tiên định danh theo UserId (nếu đã xác thực JWT), nếu chưa đăng nhập thì phân vùng theo địa chỉ IP của máy khách. Nhờ đó, một địa chỉ IP bị chặn không làm ảnh hưởng tới những người dùng hợp lệ khác."},
            {"bold": "Phản hồi chuẩn hóa HTTP 429 Too Many Requests: ", "text": "Khi vượt định mức (200 req/phút cho API chung hoặc 5 req/phút cho Login), middleware lập tức trả về mã lỗi HTTP 429 kèm thông tin thời gian thử lại (Retry-After), chặn đứng cuộc tấn công ngay tại tầng cổng API trước khi chạm tới Database."}
        ],
        "id": 43,
        "heading": "Câu 43 (Dự đoán nâng cao 8): So sánh TokenBucketLimiter và FixedWindowLimiter trong RateLimitingExtensions.cs",
        "question": "Câu 8 (Mở rộng – Rate Limiting): Trong RateLimitingExtensions.cs, tại sao nhóm lại sử dụng kết hợp 2 thuật toán khác nhau: TokenBucketLimiter (200 tokens/phút) cho Global API và FixedWindowLimiter (5 requests/phút) cho Login Policy?",
        "category": "Kiến trúc API & Bảo vệ Chống DoS",
        "fast_answer": [
            "Đặc thù của Global API (Đọc trang chủ, tìm kiếm, chuyển trang): Khi người dùng mở một trang trên Next.js, trình duyệt thường bắn song song 5–10 requests cùng lúc để lấy danh mục, danh sách món, thông tin user rồi nghỉ vài chục giây khi người dùng đọc bài. TokenBucketLimiter (xô chứa 200 thẻ, tự nạp lại mỗi phút) cho phép xử lý mượt các đợt truy cập dồn dập ngắn hạn (Traffic Bursts) của người dùng thật.",
            "Đặc thù của Endpoint Đăng nhập (/api/v1/auth/login): Người dùng bình thường chỉ bấm đăng nhập 1–2 lần. Nếu có hơn 5 lần thử mật khẩu trong vòng 1 phút từ cùng một IP, chắc chắn đó là công cụ Brute-force hoặc Credential Stuffing. FixedWindowLimiter (PermitLimit = 5, QueueLimit = 0) khóa cứng cửa sổ 1 phút và trả về ngay HTTP 429 Too Many Requests.",
            "Cách định danh Client (GetClientKey): Ưu tiên lấy theo UserId (nếu đã đăng nhập), nếu chưa đăng nhập thì lấy theo địa chỉ IP (hỗ trợ cả X-Forwarded-For)."
        ],
        "references": [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Extensions/RateLimitingExtensions.cs – Dòng 19-130]"
        ]
    },
    {
        "answers": [
            {"bold": "Cơ chế Fallback tự động của MinioStorageService.cs: ", "text": "Tại dòng 102–110 của MinioStorageService.cs, khối catch (Exception ex) when (ex is AmazonS3Exception or HttpRequestException or TaskCanceledException) bắt mọi sự cố mạng hoặc container MinIO ngừng hoạt động, ghi LogWarning và tự động gọi SaveToLocalStorageAsync(bytes, objectKey) lưu ảnh vào wwwroot/uploads để ứng dụng vẫn chạy thông suốt 100%."},
            {"bold": "Cơ chế Fail-Open an toàn của RedisCacheService.cs: ", "text": "Khi Redis không phản hồi, RedisCacheService bắt ngoại lệ và trả về giá trị mặc định (null), giúp QueryCacheBehavior tự động truy vấn trực tiếp từ PostgreSQL mà không ném lỗi 500 ra giao diện người dùng."}
        ],
        "id": 44,
        "heading": "Câu 44 (Dự đoán nâng cao 9): Cơ chế Chịu lỗi (Fault Tolerance / Graceful Degradation) khi Redis hoặc MinIO bị sập",
        "question": "Câu 9 (Mở rộng – Độ tin cậy Hệ thống): Trong hệ thống phân tán sử dụng nhiều container (PostgreSQL, Redis, MinIO), điều gì xảy ra với ứng dụng Culinary Blog nếu container Redis hoặc container MinIO bị dừng đột ngột? Mã nguồn của nhóm xử lý tình huống này như thế nào?",
        "category": "Độ tin cậy & Khả năng Chịu lỗi (Resilience)",
        "fast_answer": [
            "Triết lý thiết kế Graceful Degradation (Suy giảm nhẹ nhàng, không sập hệ thống): Redis (Caching) và MinIO (Object Storage) được thiết kế cơ chế bắt lỗi và dự phòng (Fallback) để không bao giờ làm sập luồng nghiệp vụ chính.",
            "Khi Redis bị sập (RedisCacheService.cs): Mọi hàm GetAsync, SetAsync, RemoveAsync đều bọc try-catch. Nếu kết nối Redis thất bại, dịch vụ chỉ ghi LogWarning và trả về null (coi như Cache Miss), để QueryCacheBehavior tự động lấy dữ liệu trực tiếp từ PostgreSQL.",
            "Khi MinIO S3 bị sập (MinioStorageService.cs dòng 102–110): Trong hàm UploadAsync, nếu lệnh _s3Client.PutObjectAsync ném ngoại lệ AmazonS3Exception hoặc HttpRequestException, hệ thống tự động bắt lỗi, ghi LogWarning và chuyển sang gọi SaveToLocalStorageAsync() lưu file ảnh vào thư mục cục bộ wwwroot/uploads và trả về URL hợp lệ!"
        ],
        "references": [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Storage/MinioStorageService.cs – Dòng 75-111]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Caching/RedisCacheService.cs]"
        ]
    },
    {
        "answers": [
            {"bold": "Lợi ích của chuẩn RFC 7807 ProblemDetails đối với Frontend Next.js: ", "text": "Mọi lỗi từ Backend đều trả về cùng một cấu trúc JSON thống nhất gồm: type, title, status, detail, instance và dictionary errors (nếu là lỗi FluentValidation). Nhờ đó, bộ攔 bắt lỗi error-handler.ts và Axios Interceptor ở Frontend có thể hiển thị thông báo Toast chính xác cho từng trường dữ liệu bị lỗi."},
            {"bold": "Giữ sạch tầng Application và Endpoints: ", "text": "Các Command/Query Handlers chỉ cần ném đúng DomainException ngữ nghĩa (như ForbiddenAccessException, RecipeSlugConflictException) mà không cần biết về mã trạng thái HTTP, giữ đúng tinh thần Clean Architecture."}
        ],
        "id": 45,
        "heading": "Câu 45 (Dự đoán nâng cao 10): Chuẩn hóa xử lý lỗi tập trung theo RFC 7807 ProblemDetails trong GlobalExceptionHandler.cs",
        "question": "Câu 10 (Mở rộng – Xử lý Ngoại lệ API): Thay vì dùng try-catch rải rác trong từng Endpoint, hệ thống Culinary Blog xử lý và chuẩn hóa các ngoại lệ (DomainException, ValidationException, ForbiddenAccessException...) ra phản hồi HTTP như thế nào?",
        "category": "Chuẩn Thiết kế RESTful API (RFC 7807)",
        "fast_answer": [
            "Kiến trúc xử lý lỗi tập trung: Dự án sử dụng GlobalExceptionHandler (cài đặt IExceptionHandler của ASP.NET Core 10) kết hợp ExceptionHandlingMiddleware để bắt mọi ngoại lệ chưa được xử lý ở một điểm duy nhất.",
            "Ánh xạ chính xác từ Domain/Application Exception sang mã HTTP chuẩn RFC 7807 ProblemDetails: (1) ValidationException / UnsupportedSortFieldException / InvalidDataException -> HTTP 400 Bad Request; (2) InvalidCredentialsException / UnauthorizedAccessException -> HTTP 401 Unauthorized; (3) ForbiddenAccessException -> HTTP 403 Forbidden; (4) UserNotFoundException / CategoryNotFoundException / KeyNotFoundException -> HTTP 404 Not Found; (5) RecipeSlugConflictException / UserAlreadyExistsException / ConcurrencyConflictException / RecipeAlreadyPublishedException -> HTTP 409 Conflict.",
            "Bảo mật thông tin lỗi: Với các lỗi hệ thống bất ngờ (HTTP 500), hệ thống ghi stack trace chi tiết vào Serilog kèm CorrelationId nhưng chỉ trả về thông báo chung an toàn cho Client, không làm lộ cấu trúc bảng hay chuỗi kết nối."
        ],
        "references": [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Infrastructure/GlobalExceptionHandler.cs]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Middlewares/ExceptionHandlingMiddleware.cs]"
        ]
    },
    {
        "answers": [
            {"bold": "Cơ chế tổng hợp âm thanh không cần file MP3 ngoài (Web Audio API): ", "text": "Trong CookingModeModal.tsx (dòng 34–59), hàm playCompletionChime() khởi tạo AudioContext, OscillatorNode (sóng hình sin) và GainNode để phát chuỗi 3 tần số âm nhạc D5 (587.33Hz) -> A5 (880Hz) -> D6 (1174.66Hz) trong 0.85 giây khi đồng hồ đếm ngược bước nấu về 0."},
            {"bold": "Giữ màn hình luôn sáng khi nấu ăn (Screen Wake Lock API): ", "text": "Trong useEffect của CookingModeModal.tsx, khi modal mở lên (isOpen == true), ứng dụng gọi navigator.wakeLock.request('screen') để ngăn điện thoại/máy tính bảng tự tắt màn hình trong lúc người dùng đang bận tay chế biến món ăn, và tự động giải phóng (release) khi đóng modal."}
        ],
        "id": 46,
        "heading": "Câu 46 (Dự đoán nâng cao 11): Xử lý Hydration Mismatch và Browser APIs (Web Audio, Screen Wake Lock) trong Next.js 16",
        "question": "Câu 11 (Mở rộng – Frontend Next.js 16 & React 19): Lỗi Hydration Mismatch trong Next.js là gì? Trong tính năng Cooking Focus Mode (CookingModeModal.tsx), nhóm sử dụng Web Audio API và Screen Wake Lock API (vốn chỉ tồn tại trên trình duyệt, không có trên Node.js Server). Nhóm làm thế nào để không xảy ra lỗi khi render?",
        "category": "Kỹ thuật Frontend Next.js 16 & Browser APIs",
        "fast_answer": [
            "Hydration Mismatch là gì: Xảy ra khi cây HTML được pre-render trên Server (Node.js) khác với cây DOM được React tạo ra trong lần render đầu tiên trên trình duyệt (ví dụ dùng trực tiếp window, localStorage, Date.now() hoặc Math.random() ngay trong thân hàm render).",
            "Cách xử lý an toàn trong CookingModeModal.tsx: (1) Đánh dấu 'use client' ở dòng 1; (2) Mọi truy cập tới đối tượng trình duyệt như navigator.wakeLock.request('screen') đều được đặt bên trong hook useEffect() (chỉ chạy trên trình duyệt sau khi quá trình Hydration đã hoàn tất) kèm kiểm tra điều kiện typeof window !== 'undefined' và 'wakeLock' in navigator; (3) Hàm phát âm thanh playCompletionChime() dùng window.AudioContext chỉ được kích hoạt trong callback sự kiện khi bộ đếm giờ về 0 hoặc khi người dùng bấm nút."
        ],
        "references": [
            "[Tham chiếu: culinary-blog/src/frontend/src/components/recipe-detail/CookingModeModal.tsx – Dòng 1-140]"
        ]
    },
    {
        "answers": [
            {"bold": "Kiểm thử hợp đồng dữ liệu dinh dưỡng (RecipeNutritionContractTests.cs): ", "text": "Dự án có bộ Integration Tests riêng tại RecipeNutritionContractTests.cs kiểm tra việc tạo, cập nhật và đọc 6 chỉ số dinh dưỡng (Calories, Protein, Carbohydrates, Fat, Fiber, Sodium) đảm bảo độ chính xác số thập phân HasPrecision(8, 2) từ API xuống tới PostgreSQL."},
            {"bold": "Tránh hoàn toàn chi phí JOIN bảng phụ: ", "text": "Vì 1 công thức luôn gắn liền với đúng 1 bảng thông tin dinh dưỡng (quan hệ 1-1 bắt buộc), việc dùng OwnsOne giúp lưu 6 cột ngay trên dòng Recipe mà vẫn giữ được tính đóng gói hướng đối tượng trong Domain Model."}
        ],
        "id": 47,
        "heading": "Câu 47 (Dự đoán nâng cao 12): Giá trị của Value Object (DDD OwnsOne) khi thiết kế 6 chỉ số dinh dưỡng NutritionInfo",
        "question": "Câu 12 (Mở rộng – Domain-Driven Design & EF Core): Tại sao trong thực thể Recipe, nhóm lại gom 6 chỉ số dinh dưỡng (Calories, Protein, Carbohydrates, Fat, Fiber, Sodium) vào đối tượng NutritionInfo và cấu hình entity.OwnsOne(x => x.Nutrition) thay vì tách ra một bảng riêng hoặc để 6 thuộc tính rời rạc?",
        "category": "Domain-Driven Design (DDD) & EF Core",
        "fast_answer": [
            "Góc độ Domain-Driven Design (Value Object): Thông tin dinh dưỡng của một món ăn là một cụm giá trị gắn liền với món ăn đó, không có định danh (Id) riêng biệt. Đóng gói thành class NutritionInfo giúp gom nhóm ngữ nghĩa rõ ràng và tái sử dụng logic kiểm tra hợp lệ (không âm).",
            "Góc độ Hiệu năng CSDL (EF Core OwnsOne - Table Splitting / Flattening): Khi cấu hình entity.OwnsOne(x => x.Nutrition) trong CulinaryBlogDbContext.cs (dòng 246–271), EF Core trải phẳng 6 thuộc tính này thành 6 cột decimal(8,2) (Nutrition_Calories, Nutrition_Protein...) nằm ngay trong bảng Recipes.",
            "Lợi ích kép: Code C# và JSON DTO cực kỳ sạch đẹp, có cấu trúc phân cấp ({ nutrition: { calories, protein... } }), nhưng dưới PostgreSQL lại không tốn bất kỳ phép JOIN nào khi đọc hay ghi!"
        ],
        "references": [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/CulinaryBlogDbContext.cs – Dòng 246-271]",
            "[Tham chiếu: culinary-blog/src/backend/tests/CulinaryBlog.IntegrationTests/RecipeNutritionContractTests.cs]"
        ]
    },
    {
        "answers": [
            {"bold": "Kiểm chứng toàn diện Ma trận Phân quyền (RecipeAuthorizationMatrixTests.cs): ", "text": "File RecipeAuthorizationMatrixTests.cs kiểm tra tự động hàng loạt kịch bản: người dùng ẩn danh bị chặn 401; thành viên thường (Role User) bị chặn 403 khi tạo món; Author A sửa/xóa bài của chính mình thì thành công (200/204), nhưng sửa/xóa bài của Author B thì bị chặn 403 Forbidden; Admin sửa/xóa bài của bất kỳ ai cũng thành công."},
            {"bold": "Kiểm chứng tự động Nhật ký Kiểm toán (AuditLogIntegrationTests.cs): ", "text": "File AuditLogIntegrationTests.cs kiểm tra cả quyền truy cập endpoint /api/v1/audit-logs (chỉ Admin mới được xem) lẫn việc tự động sinh bản ghi JSONB Diff khi tạo, sửa hoặc xóa mềm công thức."}
        ],
        "id": 48,
        "heading": "Câu 48 (Dự đoán nâng cao 13): Cơ chế Kiểm thử Tích hợp (Integration Tests) với WebApplicationFactory & TestAuthHandler",
        "question": "Câu 13 (Mở rộng – Kiểm thử Tự động): Trong project CulinaryBlog.IntegrationTests (47 bài test), làm thế nào nhóm kiểm tra được toàn bộ ma trận phân quyền (Anonymous, User, Author chủ sở hữu, Author khác, Admin) trên các HTTP Endpoints thật mà không làm chậm tốc độ chạy bộ test?",
        "category": "Kiểm thử Tự động (Automated Integration Testing)",
        "fast_answer": [
            "Khởi tạo In-memory Test Server với WebApplicationFactory<Program>: Lớp RecipeAuthorizationWebApplicationFactory khởi chạy toàn bộ pipeline thật của CulinaryBlog.API (Routing, Minimal API Endpoints, FluentValidation, Authorization Policies, RecipeAuthorizationHandler, EF Core Interceptors).",
            "Giả lập danh tính linh hoạt qua TestAuthHandler: Thay vì mỗi bài test phải gọi API đăng nhập tốn thời gian băm mật khẩu BCrypt/PBKDF2, bộ test đăng ký TestAuthHandler đọc trực tiếp 2 header thử nghiệm trên từng request: X-Test-UserId và X-Test-Role ('Admin', 'Author', 'User').",
            "Độ phủ kiểm thử toàn diện: Nhờ kỹ thuật này, 47 bài Integration Tests kiểm tra vét cạn mọi tổ hợp quyền hạn (401 Unauthorized, 403 Forbidden, 400 Validation Problem, 200/201 Success) và kiểm tra cả việc tự động sinh AuditLog JSONB trong vài giây."
        ],
        "references": [
            "[Tham chiếu: culinary-blog/src/backend/tests/CulinaryBlog.IntegrationTests/RecipeAuthorizationMatrixTests.cs]",
            "[Tham chiếu: culinary-blog/src/backend/tests/CulinaryBlog.IntegrationTests/AuditLogIntegrationTests.cs]",
            "[Tham chiếu: culinary-blog/src/backend/tests/CulinaryBlog.IntegrationTests/RecipeEndpointValidationTests.cs]"
        ]
    },
    {
        "answers": [
            {"bold": "Cách thức hoạt động của CorrelationIdMiddleware.cs: ", "text": "Middleware đọc header X-Correlation-ID từ request đến; nếu không có hoặc rỗng, nó khởi tạo Guid.NewGuid().ToString(). Mã này được lưu vào context.Items, gán vào response header thông qua context.Response.OnStarting và đẩy vào LogContext.PushProperty(\"CorrelationId\", correlationId) của Serilog."},
            {"bold": "Liên kết với RequestLoggingMiddleware.cs: ", "text": "Mỗi request khi hoàn tất đều được RequestLoggingMiddleware ghi nhận phương thức HTTP, đường dẫn URL, mã trạng thái StatusCode, tổng thời gian xử lý (ElapsedMs) cùng mã CorrelationId, phục vụ đắc lực cho việc giám sát hiệu năng."}
        ],
        "id": 49,
        "heading": "Câu 49 (Dự đoán nâng cao 14): Tại sao dùng Correlation ID (X-Correlation-ID) xuyên suốt từ Frontend xuống Backend?",
        "question": "Câu 14 (Mở rộng – Truy vết Hệ thống): CorrelationIdMiddleware.cs trong dự án làm nhiệm vụ gì? Tại sao trong cấu hình CORS ở Program.cs (dòng 110 & 120) lại phải khai báo cho phép header 'X-Correlation-ID'?",
        "category": "Observability & Truy vết Lỗi (Correlation ID)",
        "fast_answer": [
            "Nhiệm vụ của CorrelationIdMiddleware.cs: Khi một request đi vào API, middleware kiểm tra xem Client có gửi kèm header X-Correlation-ID hay không; nếu chưa có, nó tự sinh một mã GUID mới, gắn vào HttpContext.TraceIdentifier, đẩy vào Serilog LogContext và đính kèm lại vào Response Header X-Correlation-ID trả về cho Client.",
            "Tại sao giúp debug cực nhanh: Khi người dùng báo lỗi trên giao diện Frontend, mọi dòng log từ lúc nhận HTTP Request, kiểm tra xác thực, truy vấn EF Core cho tới GlobalExceptionHandler đều mang chung một mã X-Correlation-ID. Lập trình viên chỉ cần tìm theo mã này là lọc ra toàn bộ câu chuyện của đúng request đó giữa hàng vạn dòng log.",
            "Tại sao phải mở trong CORS WithHeaders: Vì X-Correlation-ID là một Custom HTTP Header (không phải simple header); nếu không khai báo trong WithHeaders của CORS Policy, trình duyệt sẽ chặn Preflight Request (OPTIONS) khi Axios gửi header này từ localhost:3000 sang localhost:5075."
        ],
        "references": [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Middlewares/CorrelationIdMiddleware.cs]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Program.cs – Dòng 110, 120, 248]"
        ]
    },
    {
        "answers": [
            {"bold": "Xử lý an toàn ràng buộc khóa ngoại khi dọn dẹp danh mục cũ: ", "text": "Trong CleanupLegacyRandomDataAsync (RecipeDataSeeder.cs dòng 1345–1358), trước khi xóa một danh mục cũ không nằm trong 12 danh mục chuẩn, Seeder sử dụng IgnoreQueryFilters().AnyAsync() để kiểm tra xem có bất kỳ công thức nào (kể cả công thức đã xóa mềm) còn tham chiếu tới CategoryId đó hay không. Nếu không còn thì DELETE vật lý; nếu còn thì chuyển sang đánh dấu xóa mềm UPDATE Categories SET IsDeleted = TRUE để tuyệt đối không bao giờ vi phạm ràng buộc khóa ngoại FK_Recipes_Categories_CategoryId."},
            {"bold": "Đầy đủ dữ liệu thật theo đúng yêu cầu giảng viên: ", "text": "Bộ dữ liệu gồm 12 chuyên mục và 55 công thức món ăn truyền thống Việt Nam, mỗi món đều có đầy đủ nguyên liệu định lượng, các bước chế biến chi tiết kèm thời gian hẹn giờ, hình ảnh minh họa chất lượng cao và 6 chỉ số dinh dưỡng."}
        ],
        "id": 50,
        "heading": "Câu 50 (Dự đoán nâng cao 15): Cơ chế Idempotent Seeding và Dọn dẹp Dữ liệu Ngẫu nhiên trong RecipeDataSeeder.cs",
        "question": "Câu 15 (Mở rộng – Quản trị Dữ liệu Thực tế): Khi ứng dụng khởi động nhiều lần, làm thế nào RecipeDataSeeder.cs đảm bảo dữ liệu thật (12 danh mục, 55 công thức món ăn Việt Nam, tài khoản mẫu) luôn đầy đủ mà không bị nhân bản trùng lặp (Idempotent), đồng thời xóa sạch các dữ liệu ngẫu nhiên cũ?",
        "category": "Quản trị Cơ sở Dữ liệu & Data Seeding",
        "fast_answer": [
            "Cơ chế Dọn dẹp Dữ liệu Ngẫu nhiên (CleanupLegacyRandomDataAsync - Dòng 1311): Hệ thống lấy tập hợp validSlugs của 55 món ăn Việt Nam chuẩn và 12 danh mục chuẩn. Bất kỳ công thức cũ nào của Seeder không nằm trong danh sách chuẩn (ví dụ dữ liệu Bogus/Faker tiếng Anh cũ) đều bị xóa sạch cả Ingredients, Steps, Images và Recipe; các danh mục rác không còn bài viết tham chiếu bị xóa vật lý, hoặc đánh dấu IsDeleted = true nếu còn khóa ngoại.",
            "Cơ chế Nạp dữ liệu Bất biến (Idempotent Upsert - EnsureCategoriesAsync & EnsureRecipesAsync): Hệ thống kiểm tra sự tồn tại dựa trên khóa tự nhiên duy nhất là Slug. Nếu món ăn chưa có thì INSERT mới; nếu đã có thì đồng bộ cập nhật lại Title, Description, Nutrition, Steps, Ingredients và Images theo bộ chuẩn.",
            "Kết quả: Dù khởi động lại Backend 1 lần hay 100 lần, CSDL luôn giữ đúng 12 chuyên mục và 55 công thức Việt Nam chuẩn xác, không bao giờ bị nhân đôi bản ghi."
        ],
        "references": [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/RecipeDataSeeder.cs – Dòng 1299-1590]",
            "[Tham chiếu: culinary-blog/src/backend/tests/CulinaryBlog.UnitTests/Seeder/RecipeDataSeederTests.cs]"
        ]
    }
]


# ==============================================================================
# XÂY DỰNG TRANG BÌA, MỤC LỤC TỰ ĐỘNG & BẢNG MA TRẬN TRA CỨU 50 CÂU HỎI
# ==============================================================================
def build_cover_toc_and_matrix(doc, raw_qs):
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
    p_line.paragraph_format.space_after = Pt(18)
    r_line = p_line.add_run("────────────────────  ★ ★ ★  ────────────────────")
    r_line.font.name = 'Times New Roman'
    r_line.font.size = Pt(12)
    r_line.font.bold = True
    r_line.font.color.rgb = RGBColor(217, 119, 6)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(6)
    p_title.paragraph_format.space_after = Pt(6)
    r_title = p_title.add_run("CẨM NANG ÔN TẬP & BẢO VỆ ĐỒ ÁN CUỐI KỲ")
    r_title.font.name = 'Times New Roman'
    r_title.font.size = Pt(20)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(154, 52, 18)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run("HỌC PHẦN: PHÁT TRIỂN ỨNG DỤNG WEB NÂNG CAO (PTUDWEBNC)\nĐỀ TÀI: CULINARY BLOG – NỀN TẢNG CHIA SẺ & KHÁM PHÁ CÔNG THỨC ẨM THỰC")
    r_sub.font.name = 'Times New Roman'
    r_sub.font.size = Pt(13.5)
    r_sub.font.bold = True
    r_sub.font.color.rgb = RGBColor(30, 58, 138)

    cover_headers = ["Hạng mục Tài liệu", "Nội dung Chi tiết (Đối chiếu 100% Mã nguồn Thực tế Dự án)"]
    cover_rows = [
        ["Nhóm thực hiện", "Nhóm 14: Nguyễn Nhất Minh (Nhóm trưởng), Nguyễn Trung Hiếu, Nguyễn Đoàn Gia Huy, Phạm Minh Khải"],
        ["Cấu trúc 50 Câu hỏi", "• Phần I: Tổng quan Kiến trúc & Số liệu Thực tế Dự án Culinary Blog.\n• Phần II (Câu 1 – Câu 20): Trả lời 20 Câu hỏi Lý thuyết trong đề PDF gốc.\n• Phần III (Câu 21 – Câu 26): Báo cáo Phân công, Giải thích 8 Luồng Code & Phân tích SRS.\n• Phần IV (Câu 27 – Câu 35): Giải quyết Vấn đề & Thiết kế 9 Tính năng Mới trong đề PDF gốc.\n• Phần V (Câu 36 – Câu 50): Dự đoán 15 Câu hỏi Khó & Phản biện Nâng cao Ngoài Đề."],
        ["Thiết kế Tối ưu Ghi nhớ", "Mỗi câu hỏi đều có: (1) Đề bài gốc; (2) ⚡ Khung Trả lời nhanh 15 giây; (3) 📊 Bảng So sánh Trực quan; (4) 🔍 Phân tích Chi tiết & Thực tế dự án; (5) 📁 Trích dẫn File Code & Số dòng."],
        ["Công nghệ Thực tế", ".NET 10 Minimal APIs, Clean Architecture 4 tầng, CQRS MediatR, EF Core 10, PostgreSQL 16 (GIN Index + unaccent), Redis 7, MinIO S3, Next.js 16.3.5 App Router, React 19, Auth.js v5, TanStack Query v5, Zustand."]
    ]
    add_custom_table(doc, cover_headers, cover_rows, header_bg="1E3A8A")

    add_callout_box(
        doc,
        "📌 CÁCH SỬ DỤNG MỤC LỤC & PHÍM TẮT ĐỂ TÌM CÂU HỎI TRONG 1 GIÂY:",
        [
            "Trên file PDF: Mở thanh 'Bookmarks / Outline' (Mục lục cây bên trái của trình đọc PDF Foxit, Adobe, Chrome, Edge) để bấm nhảy trực tiếp tới bất kỳ câu hỏi nào từ Câu 1 đến Câu 50.",
            "Trên file Word (.docx): Nhấn [Ctrl + F] và chọn thẻ 'Headings' (Tiêu đề), hoặc giữ [Ctrl + Click chuột trái] vào dòng bất kỳ trong Mục lục tự động ở trang sau.",
            "Ôn cấp tốc 5 phút trước giờ bảo vệ: Đọc Bảng Ma Trận Tra Cứu Nhanh 50 Câu Hỏi ngay sau trang Mục lục và các hộp màu xanh lá '⚡ TRẢ LỜI NHANH 15 GIÂY'."
        ],
        bg_color="FEF3C7",
        left_border="D97706",
        border_color="FDE68A",
        title_color=RGBColor(146, 64, 14)
    )

    doc.add_page_break()

    # MỤC LỤC TỰ ĐỘNG
    p_toc = doc.add_paragraph()
    p_toc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_toc.paragraph_format.space_before = Pt(4)
    p_toc.paragraph_format.space_after = Pt(10)
    r_toc = p_toc.add_run("MỤC LỤC CHI TIẾT TOÀN BỘ 50 CÂU HỎI & CHUYÊN ĐỀ")
    r_toc.font.name = 'Times New Roman'
    r_toc.font.size = Pt(15)
    r_toc.font.bold = True
    r_toc.font.color.rgb = RGBColor(154, 52, 18)

    add_native_toc(doc)

    doc.add_page_break()

    # BẢNG MA TRẬN TRA CỨU CẤP TỐC (CHEAT SHEET MATRIX)
    add_heading_1(doc, "BẢNG MA TRẬN TRA CỨU CẤP TỐC 50 CÂU HỎI BẢO VỆ (CHEAT-SHEET)")
    add_para(
        doc,
        "Bảng tổng hợp này tóm tắt từ khóa cốt lõi nhất và file mã nguồn đối chiếu của toàn bộ 35 câu hỏi trong đề PDF gốc và 15 câu hỏi khó dự đoán thêm ngoài đề, giúp sinh viên tra cứu tức thì:"
    )

    cheat_headers = ["Mã câu", "Phần / Chủ đề", "Tóm tắt Câu hỏi", "Từ khóa Chốt (Phản xạ 5 giây)", "File Mã nguồn Đối chiếu"]
    cheat_rows = []

    for q in raw_qs:
        qid = q["id"]
        meta = ACCURATE_META.get(qid, ACCURATE_META_PART2_3.get(qid, {}))
        cat = meta.get("category", "Lý thuyết & Thiết kế")
        h_text = meta.get("heading", q["title"])
        short_q = h_text.split(":", 1)[1].strip() if ":" in h_text else h_text
        fast_list = meta.get("fast_answer", [])
        key_summary = fast_list[0][:145] + "..." if fast_list else ""
        ref_summary = q["references"][0].replace("[Tham chiếu:", "").replace("]", "").strip() if q.get("references") else "CulinaryBlog.slnx"
        if "–" in ref_summary:
            ref_summary = ref_summary.split("–")[0].strip()
        cheat_rows.append([f"Câu {qid:02d}", cat, short_q, key_summary, ref_summary])

    for eq in EXTRA_15_HARD_QUESTIONS:
        qid = eq["id"]
        short_q = eq["heading"].split(":", 1)[1].strip() if ":" in eq["heading"] else eq["heading"]
        key_summary = eq["fast_answer"][0][:145] + "..."
        ref_summary = eq["references"][0].replace("[Tham chiếu:", "").replace("]", "").strip()
        if "–" in ref_summary:
            ref_summary = ref_summary.split("–")[0].strip()
        cheat_rows.append([f"Câu {qid:02d}*", "Dự đoán Ngoài đề", short_q, key_summary, ref_summary])

    add_custom_table(doc, cheat_headers, cheat_rows, header_bg="1E3A8A")
    doc.add_page_break()


def build_all_sections(doc, raw_qs):
    # PHẦN I: TỔNG QUAN DỰ ÁN
    add_heading_1(doc, "I. TỔNG QUAN KIẾN TRÚC & SỐ LIỆU THỰC TẾ DỰ ÁN CULINARY BLOG")
    add_para(
        doc,
        "Dự án Culinary Blog (Nhóm 14) là nền tảng chia sẻ và khám phá công thức ẩm thực trực tuyến được phát triển theo kiến trúc tách biệt hoàn toàn giữa Backend RESTful Web API (.NET 10 Minimal APIs, Clean Architecture 4 tầng) và Frontend hiện đại (Next.js 16.3.5 App Router, React 19, TypeScript)."
    )
    overview_headers = ["Thành phần Hệ thống", "Công nghệ & Kiến trúc Thực tế trong Mã nguồn", "Số liệu & Bằng chứng Triển khai"]
    overview_rows = [
        ["1. Backend Web API", ".NET 10 Minimal APIs, Clean Architecture 4 tầng (Domain, Application, Infrastructure, API), CQRS MediatR, Mapster, FluentValidation, Serilog.", "40+ RESTful Endpoints, chuẩn hóa lỗi RFC 7807 ProblemDetails, tài liệu tương tác Scalar OpenAPI 3.1 (/scalar/v1)."],
        ["2. Cơ sở dữ liệu & Tìm kiếm", "PostgreSQL 16, EF Core 10 Code-First Migrations, Value Object OwnsOne (Nutrition), Global Query Filter (!IsDeleted), Optimistic Concurrency (xmin).", "11 bảng CSDL, cột tính toán SearchVector với to_tsvector('simple', unaccent(...)) và chỉ mục đảo GIN Index; dùng .AsSplitQuery()."],
        ["3. Bảo mật & Phân quyền", "Stateless JWT Access Token (HMAC-SHA256) + Stateful Refresh Token (SHA-256 hash) có Token Rotation & Token Theft Detection.", "RBAC (AdminOnly, AuthorOrAdmin) + Resource-based Auth (RecipeAuthorizationHandler chống BOLA); Rate Limiting (200 req/p & 5 req/p)."],
        ["4. Caching, Storage & Audit", "Redis 7 Distributed Cache (QueryCacheBehavior), MinIO S3 Object Storage (AWS SDK), EF Core SaveChanges Interceptors.", "Kiểm tra chữ ký nhị phân Magic Bytes (JPEG, PNG, WebP, AVIF) kèm Local Fallback; tự động ghi nhận AuditLog JSONB Diff."],
        ["5. Frontend Next.js 16", "Next.js 16.3.5 App Router (Turbopack), React 19, Auth.js v5 (HttpOnly Cookie), TanStack Query v5, Zustand, React Hook Form + Zod.", "Chế độ nấu ăn Cooking Focus Mode (Web Audio API Chime & Screen Wake Lock), Wizard tạo món đa bước, Admin Dashboard."],
        ["6. Dữ liệu thật & Kiểm thử", "RecipeDataSeeder nạp dữ liệu ẩm thực Việt Nam thật 100%, xUnit, WebApplicationFactory, Playwright E2E.", "12 Chuyên mục & 55 Công thức món ăn Việt Nam thực tế; 71 bài test Backend (24 Unit + 47 Integration) đạt 100% Passed."]
    ]
    add_custom_table(doc, overview_headers, overview_rows, header_bg="1E3A8A")

    # PHẦN II: 20 CÂU HỎI LÝ THUYẾT (CÂU 1 - 20)
    add_heading_1(doc, "II. PHẦN I – TRẢ LỜI 20 CÂU HỎI LÝ THUYẾT (CÂU 1 ĐẾN CÂU 20)")
    for q in raw_qs[:20]:
        qid = q["id"]
        meta = ACCURATE_META.get(qid, {})
        render_question_card(
            doc,
            heading_text=meta.get("heading", q["title"]),
            full_question_text=q["title"],
            category_badge=meta.get("category", "Lý thuyết Cốt lõi"),
            fast_answer_list=meta.get("fast_answer", []),
            comparison_table_dict=meta.get("comparison_table", None),
            detailed_answers=q["answers"],
            references=q.get("references", [])
        )

    # PHẦN III: BÁO CÁO & GIẢI THÍCH MÃ NGUỒN (CÂU 21 - 26)
    add_heading_1(doc, "III. PHẦN II – BÁO CÁO PHÂN CÔNG, GIẢI THÍCH MÃ NGUỒN & PHÂN TÍCH SRS")
    for q in raw_qs[20:26]:
        qid = q["id"]
        meta = ACCURATE_META_PART2_3.get(qid, {})
        render_question_card(
            doc,
            heading_text=meta.get("heading", q["title"]),
            full_question_text=q["title"],
            category_badge=meta.get("category", "Báo cáo & Giải thích Mã nguồn"),
            fast_answer_list=meta.get("fast_answer", []),
            comparison_table_dict=meta.get("comparison_table", None),
            detailed_answers=q["answers"],
            references=q.get("references", [])
        )

    # PHẦN IV: GIẢI QUYẾT VẤN ĐỀ & THIẾT KẾ TÍNH NĂNG MỚI (CÂU 27 - 35)
    add_heading_1(doc, "IV. PHẦN III – GIẢI QUYẾT VẤN ĐỀ & THIẾT KẾ 9 TÍNH NĂNG MỚI (CÂU 1 ĐẾN CÂU 9)")
    for q in raw_qs[26:35]:
        qid = q["id"]
        meta = ACCURATE_META_PART2_3.get(qid, {})
        render_question_card(
            doc,
            heading_text=meta.get("heading", q["title"]),
            full_question_text=q["title"],
            category_badge=meta.get("category", "Giải quyết Vấn đề & Thiết kế Hệ thống"),
            fast_answer_list=meta.get("fast_answer", []),
            comparison_table_dict=meta.get("comparison_table", None),
            detailed_answers=q["answers"],
            references=q.get("references", [])
        )

    # PHẦN V (MỚI): DỰ ĐOÁN 15 CÂU HỎI KHÓ & PHẢN BIỆN NÂNG CAO NGOÀI ĐỀ (CÂU 36 - 50)
    add_heading_1(doc, "V. PHẦN MỞ RỘNG – DỰ ĐOÁN 15 CÂU HỎI KHÓ & PHẢN BIỆN NÂNG CAO NGOÀI ĐỀ")
    add_para(
        doc,
        "Phần này tổng hợp 15 câu hỏi chuyên sâu ngoài danh sách câu hỏi cố định mà hội đồng chấm đồ án rất hay hỏi xoáy khi thấy sinh viên sử dụng các kỹ thuật nâng cao (.NET 10, EF Core Interceptors, PostgreSQL xmin & GIN unaccent, Token Theft Detection, Magic Bytes, Expression Trees, Next.js 16 Hydration, Resilience Fallback):"
    )
    for eq in EXTRA_15_HARD_QUESTIONS:
        render_question_card(
            doc,
            heading_text=eq["heading"],
            full_question_text=eq["question"],
            category_badge=eq["category"],
            fast_answer_list=eq["fast_answer"],
            comparison_table_dict=eq.get("comparison_table", None),
            detailed_answers=eq.get("answers", []),
            references=eq["references"]
        )


if __name__ == "__main__":
    raw_json_path = r"C:\Users\admin\.gemini\antigravity\brain\9b9cdd9e-8704-4d25-b492-42f59b703114\scratch\raw_questions.json"
    with open(raw_json_path, "r", encoding="utf-8") as f:
        raw_qs = json.load(f)

    doc = create_document()
    build_cover_toc_and_matrix(doc, raw_qs)
    build_all_sections(doc, raw_qs)

    output_docx_paths = [
        r"D:\PTUDWEBNC_Nhom14\ON_TAP_CAU_HOI_BAO_VE_PTUDWEBNC.docx",
        r"C:\Users\admin\.gemini\antigravity\brain\9b9cdd9e-8704-4d25-b492-42f59b703114\ON_TAP_CAU_HOI_BAO_VE_PTUDWEBNC.docx"
    ]

    for p in output_docx_paths:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        doc.save(p)
        print(f"Successfully generated v2 review docx: {p}")
