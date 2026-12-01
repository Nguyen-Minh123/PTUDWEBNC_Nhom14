# -*- coding: utf-8 -*-
"""
Script tạo Hồ sơ Bảo vệ Toàn diện (In ấn đối đáp trực tiếp với Giảng viên):
HO_SO_7_TAB_CODE_CHINH_VA_ON_TAP_NHAT_MINH.docx & .pdf

Bao gồm:
1. Trang bìa & Bản đồ vị trí các file code chính của Nhóm trưởng Nguyễn Nhất Minh trong cây thư mục mã nguồn (Backend 60% & Frontend 40%).
2. Mục lục tự động chuẩn Word (TOC) giúp lật trang và tra cứu tức thì.
3. PHẦN I: Giải thích chi tiết 7 Tab File Code Chính của Nguyễn Nhất Minh (có ghi chú giải thích trực tiếp trong từng dòng code + bảng phân tích + câu chốt 30s).
   - Tab 1: Program.cs (Backend Skeleton, DI, JWT Bearer, RBAC Policies, Interceptors, HealthChecks, Middleware)
   - Tab 2: JwtService.cs (Access Token HMAC-SHA256, Claims, Refresh Token CSPRNG 64-byte)
   - Tab 3: RefreshTokenCommandHandler.cs (SHA-256 TokenHash, Token Rotation & Token Theft Detection FR-SEC-004)
   - Tab 4: RecipeAuthorizationHandler.cs (Resource-based Authorization chống BOLA / IDOR - OWASP API1)
   - Tab 5: RecipeRepository.cs & QueryableExtensions.cs (AsSplitQuery chống Cartesian Explosion, AsNoTracking, Full-Text Search & Expression Trees ApplySort)
   - Tab 6: CulinaryBlogDbContext.cs, QueryCacheBehavior.cs & AuditLogInterceptor.cs (GIN Index unaccent SearchVector, xmin RowVersion, OwnsOne Nutrition, Redis Cache-Aside & JSONB Audit Diff)
   - Tab 7: src/frontend/src/lib/api/axios.ts & các file Frontend Auth/Admin (Silent Token Refresh bằng Promise Queue failedQueue, X-Correlation-ID, RFC 7807 error-handler, Login & Admin Users Page)
4. PHẦN II: Tổng hợp Toàn bộ Bộ Câu hỏi Ôn tập & Phản biện Đồ án đã làm (Ma trận 50 câu + 35 câu gốc trong PDF + 15 câu khó dự đoán ngoài đề + 12 câu hỏi xoáy riêng Nhóm trưởng).
"""

import os
import sys
import json

sys.path.insert(0, r"D:\PTUDWEBNC_Nhom14\docs")

import docx
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

from generate_on_tap_v2 import (
    set_cell_shading,
    set_cell_margins,
    set_table_borders,
    set_callout_borders,
    add_heading_1,
    add_heading_2,
    add_para,
    add_bullet,
    add_callout_box,
    add_custom_table,
    add_native_toc,
    render_question_card,
    ACCURATE_META,
    ACCURATE_META_PART2_3,
    EXTRA_15_HARD_QUESTIONS,
)


def add_heading_3(doc, text):
    p = doc.add_heading(text, level=3)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    for r in p.runs:
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(6, 95, 70)
    return p


def add_header_and_footer_custom(doc):
    for section in doc.sections:
        header = section.header
        p_head = header.paragraphs[0] if header.paragraphs else header.add_paragraph()
        p_head.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_head = p_head.add_run("Hồ sơ 7 Tab Code Chính & Tổng hợp Câu hỏi Ôn tập – Nhóm trưởng Nguyễn Nhất Minh (2312690)")
        r_head.font.name = "Times New Roman"
        r_head.font.size = Pt(9.5)
        r_head.font.italic = True
        r_head.font.color.rgb = RGBColor(100, 116, 139)

        footer = section.footer
        p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run_prefix = p.add_run("Đồ án PTUDWEBNC – Nhóm 14 (Culinary Blog)  |  Tài liệu In ấn Đối đáp Giảng viên   |   Trang ")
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


def create_master_doc():
    doc = Document()
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(1.8)
        section.bottom_margin = Cm(1.8)
        section.left_margin = Cm(2.3)
        section.right_margin = Cm(1.8)

    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Times New Roman'
    style_normal.font.size = Pt(12)
    style_normal.font.color.rgb = RGBColor(15, 23, 42)
    style_normal._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    style_normal.paragraph_format.line_spacing = 1.22
    style_normal.paragraph_format.space_after = Pt(4)

    for level, size, color_tuple in [
        (1, 15, (154, 52, 18)),
        (2, 13, (30, 58, 138)),
        (3, 12, (6, 95, 70))
    ]:
        h_style = doc.styles[f'Heading {level}']
        h_style.font.name = 'Times New Roman'
        h_style.font.size = Pt(size)
        h_style.font.bold = True
        h_style.font.color.rgb = RGBColor(*color_tuple)
        h_style._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')

    add_header_and_footer_custom(doc)
    return doc


def add_annotated_code_block(doc, code_text, file_reference="", start_line=1):
    """
    Hiển thị khối mã nguồn có đánh số dòng và tự động tô màu nổi bật (Xanh lá đậm + In nghiêng)
    cho mọi ghi chú giải thích dòng code (// [GIẢI THÍCH]: ... hoặc dòng comment //),
    giúp khi in ra giấy cực kỳ dễ nhìn, tách biệt rõ lệnh code và lời giải thích.
    """
    rows_count = 2 if file_reference else 1
    tbl = doc.add_table(rows=rows_count, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, color="94A3B8", sz="6")

    if file_reference:
        hdr_cell = tbl.cell(0, 0)
        set_cell_shading(hdr_cell, "1E293B")  # Slate 800
        set_cell_margins(hdr_cell, top=70, bottom=70, left=130, right=130)
        p_hdr = hdr_cell.paragraphs[0]
        p_hdr.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_hdr.paragraph_format.space_after = Pt(0)
        r_hdr = p_hdr.add_run(f"📁 TỌA ĐỘ FILE TRONG THƯ MỤC MÃ NGUỒN: {file_reference}")
        r_hdr.font.name = 'Consolas'
        r_hdr.font.size = Pt(9.5)
        r_hdr.font.bold = True
        r_hdr.font.color.rgb = RGBColor(248, 250, 252)
        code_cell = tbl.cell(1, 0)
    else:
        code_cell = tbl.cell(0, 0)

    set_cell_shading(code_cell, "F8FAFC")
    set_cell_margins(code_cell, top=85, bottom=85, left=120, right=120)

    code_lines = code_text.strip('\r\n').split('\n')
    for idx, line in enumerate(code_lines):
        p_line = code_cell.paragraphs[0] if idx == 0 else code_cell.add_paragraph()
        p_line.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_line.paragraph_format.space_before = Pt(0)
        p_line.paragraph_format.space_after = Pt(1.5)
        p_line.paragraph_format.line_spacing = 1.12

        line_no = start_line + idx
        r_num = p_line.add_run(f"{line_no:03d} | ")
        r_num.font.name = 'Consolas'
        r_num.font.size = Pt(8.5)
        r_num.font.color.rgb = RGBColor(100, 116, 139)

        stripped = line.strip()
        if stripped.startswith("//") or stripped.startswith("///") or stripped.startswith("/*") or stripped.startswith("*"):
            r_comment = p_line.add_run(line)
            r_comment.font.name = 'Consolas'
            r_comment.font.size = Pt(9)
            r_comment.font.bold = True
            r_comment.font.italic = True
            r_comment.font.color.rgb = RGBColor(6, 95, 70)  # Emerald dark green (rõ nét cả khi in trắng đen lẫn in màu)
        elif " // " in line:
            code_part, comment_part = line.split(" // ", 1)
            r_code = p_line.add_run(code_part)
            r_code.font.name = 'Consolas'
            r_code.font.size = Pt(9)
            r_code.font.color.rgb = RGBColor(15, 23, 42)

            r_inl = p_line.add_run(" // " + comment_part)
            r_inl.font.name = 'Consolas'
            r_inl.font.size = Pt(9)
            r_inl.font.bold = True
            r_inl.font.italic = True
            r_inl.font.color.rgb = RGBColor(180, 83, 9)  # Amber dark
        else:
            r_code = p_line.add_run(line)
            r_code.font.name = 'Consolas'
            r_code.font.size = Pt(9)
            r_code.font.color.rgb = RGBColor(15, 23, 42)

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(0)
    p_spacer.paragraph_format.space_after = Pt(4)

def build_cover_and_directory_map(doc):
    # Banner Tiêu đề
    p_top = doc.add_paragraph()
    p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_top.paragraph_format.space_before = Pt(4)
    p_top.paragraph_format.space_after = Pt(2)
    r_top = p_top.add_run("TRƯỜNG ĐẠI HỌC KHOA HỌC TỰ NHIÊN – ĐHQG-HCM  |  KHOA CÔNG NGHỆ THÔNG TIN")
    r_top.font.name = 'Times New Roman'
    r_top.font.size = Pt(11)
    r_top.font.bold = True
    r_top.font.color.rgb = RGBColor(30, 58, 138)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(6)
    p_title.paragraph_format.space_after = Pt(4)
    r_title = p_title.add_run("HỒ SƠ BẢO VỆ ĐỒ ÁN: 7 TAB FILE CODE CHÍNH CỦA NHÓM TRƯỞNG\n(GIẢI THÍCH TỪNG DÒNG CODE) & TỔNG HỢP BỘ CÂU HỎI ÔN TẬP")
    r_title.font.name = 'Times New Roman'
    r_title.font.size = Pt(17)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(154, 52, 18)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(10)
    r_sub = p_sub.add_run("Đề tài: Hệ thống Quản lý và Chia sẻ Công thức Nấu ăn Hiện đại (Culinary Blog – Nhóm 14)\nNgười trình bày: Nguyễn Nhất Minh (MSSV: 2312690 – Nhóm trưởng / Backend Core, Security & Frontend Auth Lead)")
    r_sub.font.name = 'Times New Roman'
    r_sub.font.size = Pt(12)
    r_sub.font.bold = True
    r_sub.font.color.rgb = RGBColor(30, 58, 138)

    # Hộp tóm tắt cấu trúc tài liệu
    add_callout_box(
        doc,
        "📌 HƯỚNG DẪN SỬ DỤNG TÀI LIỆU KHI IN RA GIẤY ĐỐI ĐÁP VỚI GIẢNG VIÊN:",
        [
            "Phần Mở đầu & Mục lục: Sơ đồ cây thư mục mã nguồn chỉ rõ chính xác từng file code chính của Nguyễn Nhất Minh nằm ở đâu trong dự án (bao gồm cả Backend ~60% và Frontend ~40%), cùng Bảng 7 Tab File Code mở sẵn trên VS Code / Visual Studio.",
            "Phần I (Giải thích 7 Tab File Code Chính): Trình bày toàn bộ mã nguồn cốt lõi của 7 Tab quan trọng nhất. Mỗi đoạn code đều có GHI CHÚ TRỰC TIẾP TRONG TỪNG DÒNG CODE (in đậm nghiêng màu xanh lá) + Bảng phân tích từng dòng + Kịch bản trả lời 30 giây trước Giảng viên.",
            "Phần II (Gộp Toàn Bộ Bộ Câu Hỏi Ôn Tập Đã Làm): Bao gồm Bảng Ma trận Tra cứu Cấp tốc 50 câu (từ khóa 5 giây) + 35 Câu hỏi gốc trong đề cương PDF của Giảng viên + 15 Câu hỏi khó dự đoán ngoài đề + 12 Câu hỏi phản biện chuyên sâu dành riêng cho Nhóm trưởng."
        ],
        bg_color="FEF3C7",
        left_border="D97706",
        border_color="FDE68A",
        title_color=RGBColor(146, 64, 14)
    )

    # Mục lục tự động
    add_heading_1(doc, "MỤC LỤC TRA CỨU NHANH TOÀN BỘ HỒ SƠ (AUTO-TOC)")
    add_para(
        doc,
        "💡 Mẹo tra cứu: Khi in ra giấy, bạn nhìn số trang bên phải mục lục để lật ngay tới Tab code hoặc Câu hỏi tương ứng. Khi mở trên máy tính, giữ phím Ctrl + Click vào dòng mục lục hoặc bấm Ctrl + F (Navigation Pane) để nhảy tới ngay.",
        italic=True
    )
    add_native_toc(doc)
    doc.add_page_break()

    # Sơ đồ cây thư mục & Tọa độ file code của Nguyễn Nhất Minh
    add_heading_1(doc, "BẢN ĐỒ VỊ TRÍ CÁC FILE CODE CHÍNH CỦA NGUYỄN NHẤT MINH TRONG THƯ MỤC MÃ NGUỒN")
    add_para(
        doc,
        "Với vai trò là Nhóm trưởng (Fullstack Lead: Backend ~60% & Frontend ~40%), phần mã nguồn do Nguyễn Nhất Minh trực tiếp thiết kế và hiện thực phân bố tại các thư mục trọng yếu của dự án như sơ đồ cây thư mục dưới đây:"
    )

    tree_diagram = """D:\\PTUDWEBNC_Nhom14\\culinary-blog\\
├── docker-compose.yml                                 // [HẠ TẦNG] Đóng gói PostgreSQL 16, Redis 7, MinIO S3 & Healthcheck
├── src\\
│   ├── backend\\src\\
│   │   ├── CulinaryBlog.API\\                          // [TẦNG PRESENTATION / ENTRY POINT - .NET 10 MINIMAL APIs]
│   │   │   ├── Program.cs                             // ★ [TAB 1] Cấu hình DI, JWT Bearer, RBAC Policies, Middleware, HealthChecks
│   │   │   ├── Authorization\\
│   │   │   │   └── RecipeAuthorization.cs             // ★ [TAB 4B] Định nghĩa Policy OwnerOrAdmin & Handler kiểm tra tại Endpoint
│   │   │   ├── Endpoints\\
│   │   │   │   ├── AuthEndpoints.cs                   // [AUTH API] /api/v1/auth: register, login, refresh-token, google-login, password
│   │   │   │   ├── UserEndpoints.cs                   // [ADMIN API] /api/v1/users: danh sách user, authors, PUT /role, PUT /status
│   │   │   │   └── CategoryEndpoints.cs               // [CATEGORY API] /api/v1/categories: CRUD danh mục cho Admin
│   │   │   ├── Extensions\\
│   │   │   │   └── RateLimitingExtensions.cs          // [SECURITY] Giới hạn tốc độ TokenBucket (200 req/p) & FixedWindow Login (5 req/p)
│   │   │   └── Middlewares\\
│   │   │       ├── GlobalExceptionMiddleware.cs       // [RFC 7807] Bắt mọi Exception toàn cục & chuẩn hóa JSON ProblemDetails
│   │   │       └── SecurityHeadersMiddleware.cs       // [OWASP] Gắn CSP, X-Content-Type-Options, X-Frame-Options, Referrer-Policy
│   │   │
│   │   ├── CulinaryBlog.Application\\                  // [TẦNG APPLICATION - NGHIỆP VỤ CQRS / MEDIATR]
│   │   │   ├── Behaviors\\
│   │   │   │   └── QueryCacheBehavior.cs              // ★ [TAB 6B] MediatR Pipeline tự động đọc/ghi Redis Cache-Aside
│   │   │   ├── Common\\Extensions\\
│   │   │   │   └── QueryableExtensions.cs             // ★ [TAB 5B] Sắp xếp động đa cột an toàn bằng Expression Trees (ApplySort<T>)
│   │   │   └── Features\\
│   │   │       ├── Auth\\Commands\\RefreshTokens\\
│   │   │       │   └── RefreshTokenCommandHandler.cs  // ★ [TAB 3] Xoay vòng Token Rotation, băm SHA-256 & Token Theft Detection
│   │   │       └── Users\\Commands & Queries\\          // [USER CQRS] GetUsers, GetAuthors, UpdateUserRole, UpdateUserStatus
│   │   │
│   │   ├── CulinaryBlog.Domain\\                       // [TẦNG DOMAIN - THỰC THỂ & NGOẠI LỆ NGHIỆP VỤ CỐT LÕI]
│   │   │   ├── Entities\\RefreshToken.cs               // [ENTITY] Thực thể lưu phiên kèm hàm băm tĩnh RefreshToken.ComputeHash(SHA-256)
│   │   │   └── Exceptions\\                            // [EXCEPTIONS] UserNotFoundException, InvalidCredentialsException, ForbiddenAccess
│   │   │
│   │   └── CulinaryBlog.Infrastructure\\               // [TẦNG INFRASTRUCTURE - CSDL EF CORE, BẢO MẬT & CACHING]
│   │       ├── Authorization\\
│   │       │   └── RecipeAuthorizationHandler.cs      // ★ [TAB 4A] Resource-based Auth chống lỗ hổng BOLA / IDOR (OWASP API1)
│   │       ├── Persistence\\
│   │       │   ├── CulinaryBlogDbContext.cs           // ★ [TAB 6A] Fluent API: GIN Index SearchVector, xmin RowVersion, OwnsOne Nutrition
│   │       │   ├── Interceptors\\
│   │       │   │   └── AuditLogInterceptor.cs         // ★ [TAB 6C] EF Core Interceptor tự động ghi nhật ký kiểm toán JSONB Diff
│   │       │   └── Repositories\\
│   │       │       └── RecipeRepository.cs            // ★ [TAB 5A] Truy vấn tối ưu .AsSplitQuery(), .AsNoTracking() & Full-Text Search
│   │       └── Services\\
│   │           ├── JwtService.cs                      // ★ [TAB 2] Sinh Access Token HMAC-SHA256 & Refresh Token CSPRNG 64-byte
│   │           └── GoogleAuthService.cs               // [OAUTH2] Xác thực Google ID Token từ phía Backend Server
│   │
│   └── frontend\\src\\                                  // [TẦNG FRONTEND - NEXT.JS 16 APP ROUTER & TYPESCRIPT]
│       ├── lib\\api\\
│       │   ├── axios.ts                               // ★ [TAB 7A] Axios Interceptor gắn Bearer, X-Correlation-ID & Silent Token Refresh
│       │   └── error-handler.ts                       // ★ [TAB 7B] Bóc tách lỗi chuẩn RFC 7807 ProblemDetails & Field Validation Errors
│       ├── services\\
│       │   ├── authService.ts                         // [AUTH CLIENT] Đóng gói các hàm gọi API login, register, refresh, password
│       │   └── userService.ts                         // [USER CLIENT] Gọi API quản trị người dùng, phân quyền Role, khóa tài khoản
│       └── app\\
│           ├── (auth)\\login\\page.tsx                  // ★ [TAB 7C] Giao diện & logic Đăng nhập, Quick Demo Login, Google Login
│           ├── (auth)\\register\\page.tsx               // [AUTH UI] Giao diện Đăng ký tài khoản mới
│           ├── (auth)\\forgot-password & reset-password// [AUTH UI] Giao diện Quên mật khẩu & Đặt lại mật khẩu
│           ├── (dashboard)\\dashboard\\users\\page.tsx   // ★ [TAB 7D] Trang Quản trị Người dùng cho Admin (Đổi Role & Khóa tài khoản)
│           └── (main)\\authors\\page.tsx                // [PUBLIC UI] Trang Danh sách Đầu bếp / Tác giả ẩm thực công khai"""

    add_annotated_code_block(
        doc,
        tree_diagram,
        "Sơ đồ Cây thư mục Tổng thể các File Code do Nguyễn Nhất Minh đảm nhận (Backend 60% & Frontend 40%)",
        start_line=1
    )

    add_heading_2(doc, "0.1. Bảng Tóm tắt Tọa độ 7 Tab File Code Chính Mở Sẵn Trên Máy Demo")
    tab_headers = ["Tab", "Tên File Code Chính", "Đường dẫn tương đối trong thư mục mã nguồn", "Chức năng & Điểm nhấn kỹ thuật để trình bày với Giảng viên"]
    tab_rows = [
        [
            "Tab 1",
            "Program.cs",
            "culinary-blog/src/backend/src/CulinaryBlog.API/Program.cs",
            "Khởi tạo DI Container, cấu hình xác thực JWT Bearer (MapInboundClaims=false, ClockSkew=30s), RBAC & Resource Policies, cặp Interceptors (SoftDelete -> AuditLog), HealthChecks (/live vs /ready) và Middleware Pipeline."
        ],
        [
            "Tab 2",
            "JwtService.cs",
            "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Services/JwtService.cs",
            "Sinh JWT Access Token ký khóa đối xứng HMAC-SHA256 chứa 7 Claims định danh & Role; sinh Refresh Token 64 bytes (512 bits) bằng CSPRNG (RandomNumberGenerator); đọc Principal từ token hết hạn."
        ],
        [
            "Tab 3",
            "RefreshTokenCommandHandler.cs",
            "culinary-blog/src/backend/src/CulinaryBlog.Application/Features/Auth/Commands/RefreshTokens/RefreshTokenCommandHandler.cs",
            "Đối chiếu mã băm SHA-256 (TokenHash), phát hiện đánh cắp token (Token Theft Detection - thu hồi toàn bộ phiên khi thấy IsUsed/IsRevoked), kiểm tra khóa tài khoản (IsLockedOut) và xoay vòng Token Rotation."
        ],
        [
            "Tab 4",
            "RecipeAuthorizationHandler.cs",
            "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Authorization/RecipeAuthorizationHandler.cs",
            "Phân quyền theo tài nguyên (Resource-based Authorization) chống lỗ hổng BOLA / IDOR (OWASP API1): đối chiếu trực tiếp resource.AuthorId trong DB với Claim 'sub' trong JWT hoặc quyền Admin."
        ],
        [
            "Tab 5",
            "RecipeRepository.cs\n(& QueryableExtensions.cs)",
            "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/Repositories/RecipeRepository.cs",
            "Tối ưu truy vấn chi tiết bằng .AsSplitQuery() triệt tiêu Cartesian Explosion; dùng .AsNoTracking() cho truy vấn đọc; tìm kiếm Full-Text Search (PlainToTsQuery, Matches, Rank) & sắp xếp động Expression Trees."
        ],
        [
            "Tab 6",
            "CulinaryBlogDbContext.cs\n(& QueryCacheBehavior.cs)",
            "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/CulinaryBlogDbContext.cs",
            "Cấu hình Fluent API: cột RowVersion (xmin) chống xung đột ghi đè, cột tính toán SearchVector + unaccent() + GIN Index, Value Object OwnsOne(Nutrition), Global Query Filter (!IsDeleted) & Redis Cache Pipeline."
        ],
        [
            "Tab 7",
            "src/lib/api/axios.ts\n(& error-handler.ts, users/page.tsx)",
            "culinary-blog/src/frontend/src/lib/api/axios.ts",
            "Kiến trúc gọi API trung tâm phía Frontend Next.js 16: tự động gắn Bearer Token & X-Correlation-ID; xử lý Silent Token Refresh bằng hàng đợi Promise (failedQueue) khi gặp lỗi 401; chuẩn hóa lỗi RFC 7807."
        ]
    ]
    add_custom_table(doc, tab_headers, tab_rows, title="Bảng Tọa độ 7 Tab File Code Chính của Nhóm trưởng Nguyễn Nhất Minh")
    doc.add_page_break()


def build_part_1_tabs_1_to_4(doc):
    add_heading_1(doc, "PHẦN I – GIẢI THÍCH CHI TIẾT 7 TAB FILE CODE CHÍNH CỦA NGUYỄN NHẤT MINH (KÈM GHI CHÚ TRONG TỪNG DÒNG CODE)")
    add_para(
        doc,
        "Trong phần này, mỗi Tab file code chính đều được trích xuất chính xác từ mã nguồn dự án và được bổ sung ghi chú giải thích trực tiếp bên trong từng dòng lệnh (// [GIẢI THÍCH]: ...), đi kèm bảng phân tích chuyên sâu và kịch bản trả lời giảng viên trong 30 giây."
    )

    # ==========================================================================
    # TAB 1: PROGRAM.CS
    # ==========================================================================
    add_heading_2(doc, "TAB 1: File Program.cs – Khung Kiến trúc, JWT Bearer, RBAC Policies, Interceptors & Middleware Pipeline")
    add_bullet(doc, "Vị trí chính xác trong thư mục mã nguồn: ", "culinary-blog/src/backend/src/CulinaryBlog.API/Program.cs (Tổng cộng 335 dòng code).")
    add_bullet(doc, "Nhiệm vụ liên quan: ", "FR-BKE-001 (Dựng Backend Skeleton .NET 10), FR-BKE-005 (Global Exception & ProblemDetails), FR-SEC-003 (Chuẩn hóa JWT Bearer), FR-BKE-011 (RBAC & Policy-based Authorization).")
    add_para(
        doc,
        "Dưới đây là 2 đoạn mã nguồn cốt lõi nhất trong Program.cs đã được chèn ghi chú giải thích chi tiết trên từng dòng lệnh:"
    )

    code_tab1_part1 = """// =========================================================================
// ĐOẠN 1 (Dòng 56 - 96): CẤU HÌNH XÁC THỰC JWT BEARER & PHÂN QUYỀN TẬP TRUNG
// =========================================================================
// [GIẢI THÍCH]: Đọc thông số định danh tổ chức phát hành (Issuer) và đối tượng nhận (Audience) từ cấu hình
var jwtIssuer = builder.Configuration["Jwt:Issuer"] ?? "CulinaryBlog";
var jwtAudience = builder.Configuration["Jwt:Audience"] ?? "CulinaryBlogClient";
// [GIẢI THÍCH]: Lấy chuỗi khóa bí mật dùng để ký và kiểm tra chữ ký HMAC-SHA256 của JWT
var jwtSigningKey = builder.Configuration["Jwt:SigningKey"] 
    ?? builder.Configuration["Jwt:Secret"] 
    ?? "super-secret-key-that-is-very-long-for-hmac-sha256-1234567890";

// [GIẢI THÍCH]: Chuyển chuỗi khóa bí mật sang mảng byte UTF-8 để tạo khóa đối xứng SymmetricSecurityKey
var signingKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(jwtSigningKey));

builder.Services
    // [GIẢI THÍCH]: Đặt cơ chế xác thực mặc định của hệ thống là JwtBearer ("Bearer <token>")
    .AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer(options =>
    {
        // [GIẢI THÍCH QUAN TRỌNG]: Tắt tự động ánh xạ tên claim sang URI dài của Microsoft XML Schema.
        // Giữ nguyên tên claim ngắn chuẩn JWT là "sub" (UserId) và "role" (Vai trò).
        options.MapInboundClaims = false;
        options.TokenValidationParameters = new TokenValidationParameters
        {
            // [GIẢI THÍCH]: Kiểm tra tổ chức phát hành token (chống dùng token từ hệ thống khác)
            ValidateIssuer = !string.IsNullOrEmpty(builder.Configuration["Jwt:Issuer"]),
            ValidIssuer = jwtIssuer,
            // [GIẢI THÍCH]: Kiểm tra đối tượng thụ hưởng token có đúng là CulinaryBlogClient không
            ValidateAudience = !string.IsNullOrEmpty(builder.Configuration["Jwt:Audience"]),
            ValidAudience = jwtAudience,
            // [GIẢI THÍCH]: BẮT BUỘC xác thực chữ ký số bằng khóa bí mật của Server (chống giả mạo payload)
            ValidateIssuerSigningKey = true,
            IssuerSigningKey = signingKey,
            // [GIẢI THÍCH]: BẮT BUỘC kiểm tra thời hạn sống (exp) của Access Token
            ValidateLifetime = true,
            RequireExpirationTime = true,
            // [GIẢI THÍCH]: Chỉ cho phép độ lệch đồng hồ giữa các máy chủ tối đa 30 giây (mặc định .NET là 5 phút)
            ClockSkew = TimeSpan.FromSeconds(30),
            // [GIẢI THÍCH]: Chỉ định rõ claim đại diện cho User.Identity.Name là "sub" và Role là "role"
            NameClaimType = "sub",
            RoleClaimType = "role",
            // [GIẢI THÍCH BẢO MẬT]: Khóa cứng thuật toán hợp lệ duy nhất là HmacSha256 (chống tấn công "alg: none")
            ValidAlgorithms = [SecurityAlgorithms.HmacSha256]
        };
    });

// [GIẢI THÍCH]: Đăng ký các Chính sách Phân quyền Tập trung (Policy-based & Resource-based Authorization)
builder.Services.AddAuthorization(options =>
{
    // [GIẢI THÍCH]: Policy chỉ cho phép Quản trị viên (dùng cho Quản lý User, Category, AuditLog)
    options.AddPolicy("AdminOnly", policy => policy.RequireRole("Admin"));
    // [GIẢI THÍCH]: Policy cho phép Tác giả hoặc Quản trị viên (dùng cho Tạo công thức, Upload ảnh)
    options.AddPolicy("AuthorOrAdmin", policy => policy.RequireRole("Author", "Admin"));
    options.AddPolicy("CanPublishRecipe", policy => policy.RequireRole("Author", "Admin"));
    options.AddPolicy(RecipeAuthorizationPolicies.AuthenticatedUser, policy => policy.RequireAuthenticatedUser());
    // [GIẢI THÍCH QUAN TRỌNG]: Policy phân quyền theo tài nguyên (Resource-based) chống lỗ hổng BOLA/IDOR:
    // Kích hoạt RecipeOwnerOrAdminRequirement để kiểm tra người gọi có đúng là chủ sở hữu bài viết không.
    options.AddPolicy(RecipeAuthorizationPolicies.OwnerOrAdmin, policy => policy
        .RequireAuthenticatedUser()
        .AddRequirements(new RecipeOwnerOrAdminRequirement()));
});"""

    add_annotated_code_block(
        doc,
        code_tab1_part1,
        "culinary-blog/src/backend/src/CulinaryBlog.API/Program.cs (Đoạn 1: Dòng 56 – 96)",
        start_line=56
    )

    code_tab1_part2 = """// =========================================================================
// ĐOẠN 2 (Dòng 145 - 315): ĐĂNG KÝ DBCONTEXT + INTERCEPTORS & MIDDLEWARE PIPELINE
// =========================================================================
// [GIẢI THÍCH]: Đăng ký 2 EF Core Interceptors dưới dạng Scoped theo từng HTTP Request
builder.Services.AddScoped<SoftDeleteInterceptor>(); // Interceptor biến lệnh xóa vật lý thành xóa mềm (IsDeleted = true)
builder.Services.AddScoped<AuditLogInterceptor>();   // Interceptor tự động trích xuất JSONB Diff (OldValues/NewValues)

builder.Services.AddDbContext<CulinaryBlogDbContext>((sp, options) =>
{
    // [GIẢI THÍCH]: Kết nối PostgreSQL 16 qua Npgsql và nạp chuỗi kết nối DefaultConnection
    options.UseNpgsql(
        builder.Configuration.GetConnectionString("DefaultConnection"),
        npgsqlOptions => npgsqlOptions.MigrationsAssembly(typeof(CulinaryBlogDbContext).Assembly.FullName));

    // [GIẢI THÍCH THỨ TỰ CỰC KỲ QUAN TRỌNG]: SoftDeleteInterceptor PHẢI đứng trước AuditLogInterceptor!
    // Khi xóa bản ghi, SoftDelete chuyển trạng thái sang Modified (IsDeleted: false -> true),
    // nhờ đó AuditLogInterceptor chạy ngay sau sẽ ghi nhận được hành động "SoftDeleted" vào bảng AuditLogs.
    options.AddInterceptors(
        sp.GetRequiredService<SoftDeleteInterceptor>(),
        sp.GetRequiredService<AuditLogInterceptor>());
});

// [GIẢI THÍCH]: Thứ tự Middleware Pipeline xử lý từng HTTP Request đi vào hệ thống:
app.UseMiddleware<GlobalExceptionMiddleware>();   // 1. Bọc ngoài cùng để bắt mọi Exception & trả về chuẩn RFC 7807 ProblemDetails
app.UseMiddleware<SecurityHeadersMiddleware>();   // 2. Đính kèm các HTTP Security Headers chống XSS, Clickjacking, MIME-Sniffing
app.UseCors(corsPolicyName);                      // 3. Kiểm tra chính sách CORS (Origin, Credentials, Exposed Headers)
app.UseRateLimiter();                             // 4. Kiểm soát tần suất gọi API (TokenBucket 200 req/p & Login 5 req/p)
app.UseAuthentication();                          // 5. Giải mã & xác thực chữ ký JWT Bearer Token -> dựng ClaimsPrincipal
app.UseAuthorization();                           // 6. Kiểm tra quyền RBAC / Policy / Resource-based trước khi vào Endpoint

// [GIẢI THÍCH]: Tách biệt 2 Endpoints Health Checks chuẩn Cloud-Native (Docker / Kubernetes Probes):
// - /health/live (Liveness): Chỉ kiểm tra tiến trình .NET tự thân ("self") có bị treo hay không.
app.MapHealthChecks("/health/live", new HealthCheckOptions { Predicate = check => check.Tags.Contains("live") });
// - /health/ready (Readiness): Chạy DatabaseHealthCheck kiểm tra kết nối PostgreSQL thật sự sẵn sàng nhận truy vấn.
app.MapHealthChecks("/health/ready", new HealthCheckOptions { Predicate = check => check.Tags.Contains("ready") });"""

    add_annotated_code_block(
        doc,
        code_tab1_part2,
        "culinary-blog/src/backend/src/CulinaryBlog.API/Program.cs (Đoạn 2: Dòng 145 – 315)",
        start_line=145
    )

    add_callout_box(
        doc,
        "🎤 KỊCH BẢN TRẢ LỜI GIẢNG VIÊN KHI MỞ TAB 1 (PROGRAM.CS):",
        [
            "Câu chốt 30 giây: 'Thưa thầy, file Program.cs là nơi em thiết lập toàn bộ khung xương sống của Backend .NET 10. Có 3 điểm thiết kế em tâm đắc nhất tại đây: (1) Ở phần JWT Bearer, em tắt MapInboundClaims, siết ClockSkew xuống 30 giây và khóa cứng thuật toán HmacSha256 để chống tấn công giả mạo thuật toán; (2) Ở phần DbContext, em sắp xếp SoftDeleteInterceptor chạy trước AuditLogInterceptor để khi xóa mềm một món ăn, nhật ký kiểm toán vẫn bắt được chính xác sự thay đổi IsDeleted từ false sang true; và (3) Ở Middleware Pipeline, em đặt GlobalExceptionMiddleware bọc ngoài cùng và đặt RateLimiter đứng trước Authentication để chặn sớm các đợt tấn công Brute-force trước khi tốn CPU xử lý nghiệp vụ.'"
        ],
        bg_color="ECFDF5",
        left_border="059669",
        border_color="A7F3D0",
        title_color=RGBColor(6, 95, 70)
    )

    # ==========================================================================
    # TAB 2: JWTSERVICE.CS
    # ==========================================================================
    add_heading_2(doc, "TAB 2: File JwtService.cs – Giải thuật Sinh Access Token HMAC-SHA256 & Refresh Token CSPRNG 64-Byte")
    add_bullet(doc, "Vị trí chính xác trong thư mục mã nguồn: ", "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Services/JwtService.cs (95 dòng code).")
    add_bullet(doc, "Nhiệm vụ liên quan: ", "FR-SEC-001 (Chuẩn hóa Refresh Token), FR-SEC-003 (Chuẩn hóa JWT Bearer & Claims).")
    add_para(
        doc,
        "Toàn bộ mã nguồn thực tế của file JwtService.cs kèm ghi chú giải thích từng dòng code:"
    )

    code_tab2 = """public class JwtService : IJwtService
{
    private const string DefaultSigningKey = "super-secret-key-that-is-very-long-for-hmac-sha256-1234567890";
    private readonly IConfiguration _configuration;

    public JwtService(IConfiguration configuration)
    {
        _configuration = configuration; // [GIẢI THÍCH]: Inject IConfiguration để đọc thông số từ appsettings / biến môi trường
    }

    // [GIẢI THÍCH]: Phương thức 1 - Sinh chuỗi JWT Access Token ngắn hạn mang danh tính và quyền hạn của người dùng
    public string GenerateAccessToken(ApplicationUser user, IList<string> roles)
    {
        // [GIẢI THÍCH]: Đọc khóa bí mật, Issuer, Audience và thời gian hết hạn (mặc định 60 phút nếu không cấu hình)
        var secretKey = _configuration["Jwt:SigningKey"] ?? _configuration["Jwt:Secret"] ?? DefaultSigningKey;
        var issuer = _configuration["Jwt:Issuer"] ?? "CulinaryBlog";
        var audience = _configuration["Jwt:Audience"] ?? "CulinaryBlogClient";
        var expiryInMinutes = int.TryParse(_configuration["Jwt:ExpiryInMinutes"], out var exp) ? exp : 60;

        // [GIẢI THÍCH]: Khởi tạo khóa đối xứng 256-bit+ và thông tin ký số bằng thuật toán HMAC-SHA256
        var securityKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(secretKey));
        var credentials = new SigningCredentials(securityKey, SecurityAlgorithms.HmacSha256);

        // [GIẢI THÍCH]: Đóng gói 7 Claims định danh cốt lõi vào Payload của JWT
        var claims = new List<Claim>
        {
            new(JwtRegisteredClaimNames.Sub, user.Id),           // Claim 'sub': Mã định danh duy nhất của User (chuẩn RFC 7519)
            new(ClaimTypes.NameIdentifier, user.Id),             // Tương thích ngược với ClaimTypes.NameIdentifier của ASP.NET Core
            new(JwtRegisteredClaimNames.Email, user.Email ?? string.Empty), // Claim 'email': Địa chỉ email người dùng
            new(JwtRegisteredClaimNames.Jti, Guid.NewGuid().ToString()),    // Claim 'jti': Mã GUID độc nhất cho từng token (chống Replay)
            new("name", user.DisplayName),                       // Tên hiển thị để Frontend đọc nhanh
            new("displayName", user.DisplayName),                // Tên hiển thị đồng bộ với DTO UserProfile
            new("avatar", user.AvatarUrl ?? string.Empty)        // Đường dẫn ảnh đại diện của đầu bếp / người dùng
        };

        // [GIẢI THÍCH]: Lọc bỏ các chuỗi rỗng và loại bỏ trùng lặp Role (Distinct không phân biệt hoa thường)
        foreach (var role in roles.Where(r => !string.IsNullOrWhiteSpace(r)).Distinct(StringComparer.OrdinalIgnoreCase))
        {
            claims.Add(new Claim("role", role));                 // Claim 'role' ngắn gọn cho Frontend & RoleClaimType
            claims.Add(new Claim(ClaimTypes.Role, role));        // ClaimTypes.Role chuẩn cho hàm User.IsInRole("Admin")
        }

        // [GIẢI THÍCH]: Tạo đối tượng JwtSecurityToken với thời gian hết hạn tính theo chuẩn giờ quốc tế (DateTime.UtcNow)
        var token = new JwtSecurityToken(
            issuer: issuer,
            audience: audience,
            claims: claims,
            expires: DateTime.UtcNow.AddMinutes(expiryInMinutes),
            signingCredentials: credentials);

        // [GIẢI THÍCH]: Tuần tự hóa đối tượng token thành chuỗi 3 phần "Header.Payload.Signature" chuẩn Base64Url
        return new JwtSecurityTokenHandler().WriteToken(token);
    }

    // [GIẢI THÍCH]: Phương thức 2 - Sinh chuỗi Refresh Token dài hạn có độ ngẫu nhiên mật mã học cao
    public string GenerateRefreshToken()
    {
        var randomNumber = new byte[64]; // [GIẢI THÍCH]: Cấp phát mảng 64 bytes (tương đương 512 bits entropy)
        // [GIẢI THÍCH BẢO MẬT]: Dùng bộ sinh số ngẫu nhiên mật mã học CSPRNG của Hệ điều hành (RandomNumberGenerator),
        // TUYỆT ĐỐI không dùng lớp System.Random thông thường vì System.Random có thể bị đoán trước quy luật từ seed thời gian.
        using var rng = RandomNumberGenerator.Create();
        rng.GetBytes(randomNumber);      // Điền 64 bytes ngẫu nhiên an toàn tuyệt đối vào mảng
        return Convert.ToBase64String(randomNumber); // Mã hóa mảng byte sang chuỗi Base64 (dài 88 ký tự) để truyền tải
    }

    // [GIẢI THÍCH]: Phương thức 3 - Trích xuất thông tin ClaimsPrincipal từ một Access Token đã hết hạn (hỗ trợ đối chiếu khi Refresh)
    public ClaimsPrincipal? GetPrincipalFromExpiredToken(string token)
    {
        var secretKey = _configuration["Jwt:SigningKey"] ?? _configuration["Jwt:Secret"] ?? DefaultSigningKey;
        var tokenValidationParameters = new TokenValidationParameters
        {
            ValidateAudience = false,
            ValidateIssuer = false,
            ValidateIssuerSigningKey = true, // [GIẢI THÍCH]: Vẫn bắt buộc kiểm tra chữ ký khóa bí mật phải hợp lệ
            IssuerSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(secretKey)),
            ValidateLifetime = false         // [GIẢI THÍCH]: Tắt kiểm tra hạn sử dụng vì token này đã hết hạn cần làm mới
        };

        var tokenHandler = new JwtSecurityTokenHandler();
        var principal = tokenHandler.ValidateToken(token, tokenValidationParameters, out var securityToken);

        // [GIẢI THÍCH]: Kiểm tra nghiêm ngặt Header.Alg của token phải đúng là HmacSha256, nếu khác lập tức ném ngoại lệ
        if (securityToken is not JwtSecurityToken jwtSecurityToken ||
            !jwtSecurityToken.Header.Alg.Equals(SecurityAlgorithms.HmacSha256, StringComparison.InvariantCultureIgnoreCase))
        {
            throw new SecurityTokenException("Invalid token");
        }
        return principal;
    }
}"""

    add_annotated_code_block(
        doc,
        code_tab2,
        "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Services/JwtService.cs (Dòng 12 – 95)",
        start_line=12
    )

    add_callout_box(
        doc,
        "🎤 KỊCH BẢN TRẢ LỜI GIẢNG VIÊN KHI MỞ TAB 2 (JWTSERVICE.CS):",
        [
            "Câu chốt 30 giây: 'Thưa thầy, file JwtService.cs đảm nhiệm việc cấp phát hai loại token với hai bản chất hoàn toàn khác nhau: (1) Access Token được em sinh bằng JwtSecurityToken ký HMAC-SHA256 mang theo 7 claims định danh (đặc biệt có claim jti là một mã GUID mới cho mỗi lần cấp để chống trùng lặp token) và danh sách Role đã lọc trùng; (2) Còn Refresh Token ở dòng 61–67 được em sinh bằng RandomNumberGenerator.Create() (bộ sinh số ngẫu nhiên mật mã học CSPRNG 64 bytes = 512 bits) thay vì hàm Random() thông thường, đảm bảo kẻ tấn công không bao giờ dự đoán được chuỗi Refresh Token tiếp theo.'"
        ],
        bg_color="ECFDF5",
        left_border="059669",
        border_color="A7F3D0",
        title_color=RGBColor(6, 95, 70)
    )

    # ==========================================================================
    # TAB 3: REFRESHTOKENCOMMANDHANDLER.CS
    # ==========================================================================
    add_heading_2(doc, "TAB 3: File RefreshTokenCommandHandler.cs – Xoay Vòng Khóa Phiên (Token Rotation), Băm SHA-256 & Phát Hiện Đánh Cắp (Token Theft Detection)")
    add_bullet(doc, "Vị trí chính xác trong thư mục mã nguồn: ", "culinary-blog/src/backend/src/CulinaryBlog.Application/Features/Auth/Commands/RefreshTokens/RefreshTokenCommandHandler.cs (118 dòng code).")
    add_bullet(doc, "Nhiệm vụ liên quan: ", "FR-SEC-001 (Mã hóa Refresh Token SHA-256), FR-SEC-002 (Token Rotation), FR-SEC-004 (Token Theft Detection).")
    add_para(
        doc,
        "Đây là file thể hiện rõ nhất chiều sâu bảo mật của Nhóm trưởng Nguyễn Nhất Minh. Toàn bộ mã nguồn đã được ghi chú chi tiết trên từng dòng:"
    )

    code_tab3 = """public class RefreshTokenCommandHandler : IRequestHandler<RefreshTokenCommand, AuthResponseDto>
{
    private readonly IApplicationDbContext _dbContext;
    private readonly IJwtService _jwtService;

    public RefreshTokenCommandHandler(IApplicationDbContext dbContext, IJwtService jwtService)
    {
        _dbContext = dbContext;
        _jwtService = jwtService;
    }

    public async Task<AuthResponseDto> Handle(RefreshTokenCommand request, CancellationToken cancellationToken)
    {
        // [BƯỚC 1]: Kiểm tra đầu vào không được rỗng
        if (string.IsNullOrWhiteSpace(request.RefreshToken))
        {
            throw new InvalidCredentialsException("Refresh token không được để trống.");
        }

        // [BƯỚC 2 - BẢO MẬT CSDL (FR-SEC-001)]: Băm chuỗi Refresh Token gửi lên bằng thuật toán một chiều SHA-256.
        // Trong bảng RefreshTokens, hệ thống đối chiếu qua mã băm TokenHash để nếu lộ DB cũng không lộ chuỗi token gốc!
        var tokenHash = RefreshToken.ComputeHash(request.RefreshToken);

        // [BƯỚC 3]: Truy vấn tìm bản ghi RefreshToken trong PostgreSQL kèm thông tin User sở hữu (.Include(rt => rt.User))
        var token = await _dbContext.RefreshTokens
            .Include(rt => rt.User)
            .FirstOrDefaultAsync(rt => rt.TokenHash == tokenHash || rt.Token == request.RefreshToken, cancellationToken);

        if (token == null)
        {
            throw new InvalidCredentialsException("Refresh token không hợp lệ hoặc không tồn tại.");
        }

        // =====================================================================
        // [BƯỚC 4 - PHÁT HIỆN ĐÁNH CẮP TOKEN (FR-SEC-004: TOKEN THEFT DETECTION)]
        // Nếu token gửi lên ĐÃ TỪNG ĐƯỢC SỬ DỤNG (IsUsed == true) hoặc ĐÃ BỊ THU HỒI (IsRevoked == true),
        // đây là bằng chứng chắc chắn có kẻ tấn công (hoặc phiên bất hợp pháp) đang tái sử dụng token cũ (Replay Attack)!
        // =====================================================================
        if (token.IsUsed || token.IsRevoked)
        {
            // [PHẢN ỨNG PHÒNG VỆ TỨC THÌ]: Truy vấn toàn bộ các Refresh Tokens còn hiệu lực của UserId này
            var compromisedTokens = await _dbContext.RefreshTokens
                .Where(rt => rt.UserId == token.UserId && !rt.IsRevoked)
                .ToListAsync(cancellationToken);

            // [THU HỒI TOÀN BỘ PHIÊN]: Đánh dấu IsRevoked = true cho tất cả các phiên trên mọi thiết bị của User
            foreach (var compromised in compromisedTokens)
            {
                compromised.IsRevoked = true;
            }

            await _dbContext.SaveChangesAsync(cancellationToken); // Lưu trạng thái khóa toàn bộ phiên xuống DB

            // Ném lỗi 401 kèm cảnh báo bảo mật buộc người dùng thật phải xác thực lại bằng mật khẩu
            throw new InvalidCredentialsException("Cảnh báo bảo mật: Phát hiện hành vi tái sử dụng token (Token Theft). Toàn bộ phiên đăng nhập đã bị hủy bỏ để bảo đảm an toàn.");
        }

        // [BƯỚC 5]: Kiểm tra thời hạn sống (ExpiresAt) của Refresh Token (7 ngày)
        if (token.ExpiresAt < DateTime.UtcNow)
        {
            token.IsRevoked = true;
            await _dbContext.SaveChangesAsync(cancellationToken);
            throw new InvalidCredentialsException("Phiên đăng nhập đã hết hạn. Vui lòng đăng nhập lại.");
        }

        // [BƯỚC 6]: Kiểm tra tài khoản người dùng có tồn tại và có đang bị Admin khóa (IsLockedOut) hay không
        var user = token.User ?? await _dbContext.Users.FirstOrDefaultAsync(u => u.Id == token.UserId, cancellationToken)
            ?? throw new InvalidCredentialsException("Người dùng không tồn tại.");

        if (user.IsLockedOut) // Nếu Admin vừa khóa tài khoản trên trang /dashboard/users
        {
            token.IsRevoked = true;
            await _dbContext.SaveChangesAsync(cancellationToken);
            // Ném ForbiddenAccessException (HTTP 403) chặn đứng ngay việc gia hạn phiên!
            throw new ForbiddenAccessException("Tài khoản của bạn đã bị khóa hoặc vô hiệu hóa bởi Quản trị viên.");
        }

        // =====================================================================
        // [BƯỚC 7 - XOAY VÒNG KHÓA PHIÊN (FR-SEC-002: REFRESH TOKEN ROTATION)]
        // Mỗi Refresh Token chỉ được phép dùng ĐÚNG 1 LẦN DUY NHẤT!
        // =====================================================================
        token.IsUsed = true; // Đánh dấu token hiện tại đã được sử dụng

        // Truy vấn danh sách Role mới nhất của User từ bảng AspNetUserRoles & AspNetRoles
        var roles = await (from ur in _dbContext.UserRoles
                           join r in _dbContext.Roles on ur.RoleId equals r.Id
                           where ur.UserId == user.Id && r.Name != null
                           select r.Name!).ToListAsync(cancellationToken);

        // Sinh cặp Access Token mới và Refresh Token mới
        var newAccessToken = _jwtService.GenerateAccessToken(user, roles);
        var newRefreshTokenString = _jwtService.GenerateRefreshToken();
        var newRefreshTokenHash = RefreshToken.ComputeHash(newRefreshTokenString);

        // Ghi vết liên kết gia phả token: Token cũ bị thay thế bởi mã băm của Token mới (ReplacedByTokenHash)
        token.ReplacedByTokenHash = newRefreshTokenHash;

        // Lưu bản ghi Refresh Token mới xuống PostgreSQL với hạn dùng 7 ngày tiếp theo
        var newRefreshTokenEntity = new RefreshToken
        {
            Id = Guid.NewGuid(),
            Token = string.Empty,             // Không lưu chuỗi thô, chỉ lưu mã băm vào cột TokenHash
            TokenHash = newRefreshTokenHash,  // Lưu mã băm SHA-256
            UserId = user.Id,
            CreatedAt = DateTime.UtcNow,
            ExpiresAt = DateTime.UtcNow.AddDays(7),
            IsUsed = false,
            IsRevoked = false
        };

        _dbContext.RefreshTokens.Add(newRefreshTokenEntity);
        await _dbContext.SaveChangesAsync(cancellationToken);

        return new AuthResponseDto(newAccessToken, newRefreshTokenString, user.Adapt<UserProfileDto>() with { Roles = roles });
    }
}"""

    add_annotated_code_block(
        doc,
        code_tab3,
        "culinary-blog/src/backend/src/CulinaryBlog.Application/Features/Auth/Commands/RefreshTokens/RefreshTokenCommandHandler.cs (Dòng 12 – 118)",
        start_line=12
    )

    add_callout_box(
        doc,
        "🎤 KỊCH BẢN TRẢ LỜI GIẢNG VIÊN KHI MỞ TAB 3 (REFRESHTOKENCOMMANDHANDLER.CS):",
        [
            "Câu chốt 30 giây: 'Thưa thầy, file RefreshTokenCommandHandler.cs giải quyết triệt để rủi ro mất cắp phiên đăng nhập qua 3 chốt chặn: (1) Ở dòng 32 và 108, em không lưu chuỗi Refresh Token thô xuống DB mà băm một chiều bằng SHA-256 (RefreshToken.ComputeHash) vào cột TokenHash; (2) Ở dòng 89–98, em áp dụng Refresh Token Rotation: mỗi lần làm mới, token cũ bị đánh dấu IsUsed = true ngay lập tức và cấp một cặp token mới có liên kết ReplacedByTokenHash; và (3) Ở dòng 46–61 (Token Theft Detection), nếu kẻ tấn công đánh cắp được một Refresh Token cũ đã dùng và gửi lên, hệ thống phát hiện cờ IsUsed == true sẽ lập tức quét bảng RefreshTokens và đánh dấu IsRevoked = true cho TOÀN BỘ phiên của người dùng đó, buộc đăng nhập lại từ đầu.'"
        ],
        bg_color="ECFDF5",
        left_border="059669",
        border_color="A7F3D0",
        title_color=RGBColor(6, 95, 70)
    )

    # ==========================================================================
    # TAB 4: RECIPEAUTHORIZATIONHANDLER.CS & RECIPEAUTHORIZATION.CS
    # ==========================================================================
    add_heading_2(doc, "TAB 4: File RecipeAuthorizationHandler.cs – Phân Quyền Theo Tài Nguyên (Resource-Based Authorization) Chống Lỗ Hổng BOLA / IDOR")
    add_bullet(doc, "Vị trí chính xác trong thư mục mã nguồn: ", "• culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Authorization/RecipeAuthorizationHandler.cs (53 dòng)\n• culinary-blog/src/backend/src/CulinaryBlog.API/Authorization/RecipeAuthorization.cs (95 dòng)")
    add_bullet(doc, "Nhiệm vụ liên quan: ", "FR-BKE-009 & FR-BKE-012 (Hoàn thiện Resource-Based Authorization chống lỗ hổng BOLA - OWASP API Security Top 1).")
    add_para(
        doc,
        "Nếu chỉ dùng phân quyền theo vai trò RBAC ([Authorize(Roles = \"Author\")]), thì Đầu bếp A có thể truyền ID món ăn của Đầu bếp B lên API PUT/DELETE để sửa hoặc xóa bài của người khác (lỗ hổng Broken Object Level Authorization - BOLA / IDOR). Tab 4 dưới đây chặn đứng hoàn toàn lỗ hổng này:"
    )

    code_tab4 = """// =========================================================================
// FILE 1: CulinaryBlog.Infrastructure/Authorization/RecipeAuthorizationHandler.cs
// =========================================================================
public static class RecipeOperations
{
    // [GIẢI THÍCH]: Định nghĩa 6 thao tác nghiệp vụ cụ thể trên tài nguyên Recipe
    public static readonly OperationAuthorizationRequirement Create  = new() { Name = nameof(Create) };
    public static readonly OperationAuthorizationRequirement Read    = new() { Name = nameof(Read) };
    public static readonly OperationAuthorizationRequirement Update  = new() { Name = nameof(Update) };
    public static readonly OperationAuthorizationRequirement Delete  = new() { Name = nameof(Delete) };
    public static readonly OperationAuthorizationRequirement Publish = new() { Name = nameof(Publish) };
    public static readonly OperationAuthorizationRequirement Archive = new() { Name = nameof(Archive) };
}

public sealed class RecipeAuthorizationHandler
    : AuthorizationHandler<OperationAuthorizationRequirement, Recipe>
{
    protected override Task HandleRequirementAsync(
        AuthorizationHandlerContext context,
        OperationAuthorizationRequirement requirement,
        Recipe resource) // [GIẢI THÍCH]: 'resource' chính là thực thể Recipe thực tế vừa được tải từ PostgreSQL lên
    {
        // [QUY TẮC 1 - QUYỀN ADMIN]: Nếu người gọi có Role "Admin" trong JWT Claims -> Cấp quyền toàn bộ (Succeed)
        if (context.User.IsInRole("Admin"))
        {
            context.Succeed(requirement);
            return Task.CompletedTask;
        }

        // [QUY TẮC 2 - QUYỀN ĐỌC]: Nếu thao tác là Read (Xem công thức) -> Cho phép
        if (requirement.Name == RecipeOperations.Read.Name)
        {
            context.Succeed(requirement);
            return Task.CompletedTask;
        }

        // [QUY TẮC 3 - KIỂM TRA CHỦ SỞ HỮU (CHỐNG BOLA / IDOR)]:
        // Trích xuất mã định danh userId trực tiếp từ Claim "sub" hoặc NameIdentifier trong JWT đã xác thực chữ ký
        var userId = context.User.FindFirst("sub")?.Value 
            ?? context.User.FindFirst(ClaimTypes.NameIdentifier)?.Value;

        // So sánh không phân biệt hoa thường giữa resource.AuthorId (chủ bài viết dưới DB) và userId (người đang gọi API).
        // Nếu khớp 100% -> Gọi context.Succeed(requirement). Nếu không khớp -> Không gọi Succeed -> Trả về HTTP 403 Forbidden!
        if (!string.IsNullOrEmpty(userId) &&
            string.Equals(resource.AuthorId, userId, StringComparison.OrdinalIgnoreCase))
        {
            context.Succeed(requirement);
        }

        return Task.CompletedTask;
    }
}"""

    add_annotated_code_block(
        doc,
        code_tab4,
        "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Authorization/RecipeAuthorizationHandler.cs (Dòng 8 – 53)",
        start_line=8
    )

    add_callout_box(
        doc,
        "🎤 KỊCH BẢN TRẢ LỜI GIẢNG VIÊN KHI MỞ TAB 4 (RECIPEAUTHORIZATIONHANDLER.CS):",
        [
            "Câu chốt 30 giây: 'Thưa thầy, Tab 4 là nơi em hiện thực cơ chế Resource-based Authorization để chống lỗ hổng BOLA / IDOR đứng số 1 trong OWASP API Security Top 10. Khi một Author gửi yêu cầu sửa, xóa hoặc xuất bản công thức, hệ thống không chỉ kiểm tra họ có Role Author hay không, mà còn nạp thực thể Recipe từ DB lên và đưa vào RecipeAuthorizationHandler. Tại dòng 42–49, em trích xuất userId từ Claim sub trong JWT và đối chiếu trực tiếp với resource.AuthorId của bài viết. Nếu Author A cố tình đổi GUID trên URL để sửa hoặc xóa bài của Author B, hàm không gọi context.Succeed() và chặn đứng ngay với mã lỗi 403 Forbidden.'"
        ],
        bg_color="ECFDF5",
        left_border="059669",
        border_color="A7F3D0",
        title_color=RGBColor(6, 95, 70)
    )


def build_part_1_tabs_5_to_7(doc):
    # ==========================================================================
    # TAB 5: RECIPEREPOSITORY.CS & QUERYABLEEXTENSIONS.CS
    # ==========================================================================
    add_heading_2(doc, "TAB 5: File RecipeRepository.cs (& QueryableExtensions.cs) – Tối Ưu Truy Vấn .AsSplitQuery(), .AsNoTracking(), Full-Text Search & Expression Trees")
    add_bullet(doc, "Vị trí chính xác trong thư mục mã nguồn: ", "• culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/Repositories/RecipeRepository.cs (133 dòng)\n• culinary-blog/src/backend/src/CulinaryBlog.Application/Common/Extensions/QueryableExtensions.cs (157 dòng)")
    add_bullet(doc, "Nhiệm vụ liên quan: ", "FR-BKE-003 (API Tìm kiếm nâng cao Full-Text Search), FR-BKE-004 (Tối ưu truy vấn chi tiết với AsSplitQuery & Eager Loading).")
    add_para(
        doc,
        "Tab 5 giải quyết 3 bài toán hiệu năng cơ sở dữ liệu quan trọng nhất: (1) Triệt tiêu hiện tượng bùng nổ tích Descartes (Cartesian Explosion) khi nạp đồng thời nhiều bảng con 1-N; (2) Giải phóng bộ nhớ Change Tracker bằng .AsNoTracking() kết hợp xếp hạng độ khớp Full-Text Search; và (3) Sắp xếp động đa cột an toàn 100% trước SQL Injection bằng Expression Trees:"
    )

    code_tab5_part1 = """// =========================================================================
// FILE 1: CulinaryBlog.Infrastructure/Persistence/Repositories/RecipeRepository.cs
// =========================================================================
public class RecipeRepository : IRecipeRepository
{
    private readonly CulinaryBlogDbContext _db;
    public RecipeRepository(CulinaryBlogDbContext db) => _db = db;

    // [PHƯƠNG THỨC 1 - LẤY CHI TIẾT CÔNG THỨC THEO SLUG HOẶC ID (FR-BKE-004)]
    public async Task<Recipe?> GetBySlugWithDetailsAsync(string slug, CancellationToken ct = default)
    {
        return await _db.Recipes
            // [GIẢI THÍCH CỰC KỲ QUAN TRỌNG]: .AsSplitQuery() yêu cầu EF Core tách thành các câu lệnh SELECT riêng biệt
            // cho từng bảng con 1-N (Steps, Ingredients, Images) thay vì gộp chung vào 1 câu LEFT JOIN khổng lồ!
            // Nếu dùng Single Query (LEFT JOIN), 1 món có 10 bước x 15 nguyên liệu x 5 ảnh sẽ nhân bản thành 750 dòng trùng lặp (Cartesian Explosion).
            // Nhờ .AsSplitQuery(), PostgreSQL chỉ trả về 1 + 10 + 15 + 5 = 31 dòng gọn nhẹ, giảm hơn 90% băng thông mạng!
            .AsSplitQuery()
            .Include(r => r.Category)                             // Nạp thông tin Danh mục (1-1)
            .Include(r => r.Author)                               // Nạp thông tin Đầu bếp / Tác giả (1-1)
            .Include(r => r.Steps.OrderBy(s => s.StepNumber))     // Nạp danh sách Bước nấu sắp xếp sẵn theo StepNumber (1-N)
            .Include(r => r.Ingredients.OrderBy(i => i.OrderIndex)) // Nạp danh sách Nguyên liệu sắp xếp theo OrderIndex (1-N)
            .Include(r => r.Images)                               // Nạp bộ sưu tập Hình ảnh minh họa (1-N)
            .FirstOrDefaultAsync(r => r.Slug == slug, ct);
    }

    // [PHƯƠNG THỨC 2 - TRUY VẤN DANH SÁCH PHÂN TRANG & TÌM KIẾM TOÀN VĂN (FR-BKE-003)]
    public async Task<IReadOnlyList<Recipe>> GetPagedAsync(
        int page, int pageSize, Guid? categoryId = null, RecipeStatus? status = null,
        string? keyword = null, CancellationToken cancellationToken = default)
    {
        // [GIẢI THÍCH]: .AsNoTracking() tắt hoàn toàn cơ chế Snapshot Change Tracking của EF Core
        // cho truy vấn chỉ đọc (Read-only), giúp tiết kiệm ~40% RAM và tăng tốc độ khởi tạo đối tượng.
        var query = _db.Recipes.AsNoTracking();

        // [GIẢI THÍCH]: Lọc động theo Danh mục (CategoryId) và Trạng thái bài viết (Published/Draft/Archived)
        if (categoryId.HasValue)
            query = query.Where(r => r.CategoryId == categoryId.Value);

        if (status.HasValue)
            query = query.Where(r => r.Status == status.Value);

        // [GIẢI THÍCH FULL-TEXT SEARCH POSTGRESQL]: Nếu người dùng nhập từ khóa tìm kiếm (keyword)
        if (!string.IsNullOrWhiteSpace(keyword))
        {
            // Chuyển chuỗi từ khóa người dùng nhập thành đối tượng truy vấn từ vựng tsquery ('simple')
            var tsQuery = EF.Functions.PlainToTsQuery("simple", keyword);
            // Dùng toán tử @@ (Matches) quét trực tiếp trên chỉ mục đảo GIN Index của cột SearchVector
            // và sắp xếp kết quả theo điểm độ khớp ts_rank (Rank) từ cao xuống thấp!
            query = query.Where(r => r.SearchVector!.Matches(tsQuery))
                         .OrderByDescending(r => r.SearchVector!.Rank(tsQuery));
        }
        else
        {
            // Nếu không tìm kiếm theo từ khóa thì mặc định sắp xếp món mới nhất lên đầu
            query = query.OrderByDescending(r => r.CreatedAt);
        }

        // [GIẢI THÍCH PHÂN TRANG]: Bỏ qua (page - 1) * pageSize dòng đầu và chỉ lấy đúng pageSize dòng của trang hiện tại
        return await query
            .Skip((page - 1) * pageSize)
            .Take(pageSize)
            .Include(r => r.Category)
            .Include(r => r.Author)
            .Include(r => r.Images)
            .ToListAsync(cancellationToken);
    }
}"""

    add_annotated_code_block(
        doc,
        code_tab5_part1,
        "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/Repositories/RecipeRepository.cs (Dòng 38 – 109)",
        start_line=38
    )

    code_tab5_part2 = """// =========================================================================
// FILE 2 (BỔ TRỢ TAB 5): CulinaryBlog.Application/Common/Extensions/QueryableExtensions.cs
// Sắp xếp động đa tiêu chí (?sort=-createdAt,title) bằng Expression Trees
// =========================================================================
foreach (var clause in sortClauses) // [GIẢI THÍCH]: Duyệt qua từng tiêu chí sắp xếp phân tách bởi dấu phẩy ','
{
    var isDescending = clause.StartsWith('-');          // Dấu '-' ở đầu biểu thị sắp xếp giảm dần (DESC)
    var rawFieldName = clause.TrimStart('-', '+').Trim(); // Cắt bỏ dấu '-' hoặc '+' để lấy tên trường thuần túy

    // [CHỐT CHẶN BẢO MẬT WHITELIST]: Kiểm tra tên trường có nằm trong danh sách trắng allowedFields không.
    // Nếu người dùng truyền trường lạ -> Ném ngay UnsupportedSortFieldException (trả về HTTP 400 ProblemDetails).
    if (allowedSet != null && !allowedSet.Contains(rawFieldName))
        throw new UnsupportedSortFieldException(rawFieldName, typeof(T).Name, allowedFields!);

    // [KIỂM TRA REFLECTION]: Đối chiếu tên trường với thuộc tính thực tế của Entity T
    if (!entityProperties.TryGetValue(propertyName, out var property))
        throw new UnsupportedSortFieldException(rawFieldName, typeof(T).Name, validProps);

    // [DỰNG CÂY BIỂU THỨC ĐỘNG - EXPRESSION TREE]: Tạo biểu thức Lambda x => x.Property đúng kiểu dữ liệu gốc
    var parameter = Expression.Parameter(typeof(T), "x");                  // Tạo tham số đại diện 'x' kiểu T
    var propertyAccess = Expression.MakeMemberAccess(parameter, property); // Truy cập thuộc tính 'x.Property'
    var orderByExpression = Expression.Lambda(propertyAccess, parameter);  // Đóng gói thành Lambda 'x => x.Property'

    // Tiêu chí đầu tiên dùng OrderBy / OrderByDescending; các tiêu chí sau tự động nối chuỗi ThenBy / ThenByDescending
    var methodName = isFirst
        ? (isDescending ? nameof(Queryable.OrderByDescending) : nameof(Queryable.OrderBy))
        : (isDescending ? nameof(Queryable.ThenByDescending) : nameof(Queryable.ThenBy));

    // Gọi động phương thức Queryable.OrderBy<T, TProp>(currentQuery, x => x.Property) để EF Core dịch sang SQL ORDER BY chuẩn
    var resultExpression = Expression.Call(
        typeof(Queryable), methodName,
        new[] { typeof(T), property.PropertyType },
        currentQuery.Expression, Expression.Quote(orderByExpression));

    currentQuery = currentQuery.Provider.CreateQuery<T>(resultExpression);
    isFirst = false;
}"""

    add_annotated_code_block(
        doc,
        code_tab5_part2,
        "culinary-blog/src/backend/src/CulinaryBlog.Application/Common/Extensions/QueryableExtensions.cs (Dòng 56 – 105)",
        start_line=56
    )

    add_callout_box(
        doc,
        "🎤 KỊCH BẢN TRẢ LỜI GIẢNG VIÊN KHI MỞ TAB 5 (RECIPEREPOSITORY.CS & QUERYABLEEXTENSIONS.CS):",
        [
            "Câu chốt 30 giây: 'Thưa thầy, ở Tab 5 em tối ưu tầng truy vấn dữ liệu ở 3 điểm: (1) Trong hàm GetBySlugWithDetailsAsync (dòng 41), vì một Recipe có tới 3 tập hợp con 1-N là Steps, Ingredients và Images, em dùng .AsSplitQuery() để tách thành các câu SELECT độc lập, triệt tiêu hoàn toàn hiện tượng nhân bản dòng dữ liệu Cartesian Explosion của phép LEFT JOIN; (2) Trong hàm GetPagedAsync (dòng 83–96), em dùng .AsNoTracking() kết hợp hàm PlainToTsQuery và SearchVector.Rank() để tìm kiếm toàn văn trên chỉ mục GIN và xếp hạng bài viết khớp nhất lên đầu; và (3) Trong QueryableExtensions.cs, em dùng Expression Trees kết hợp Whitelist allowedFields để hỗ trợ sắp xếp động đa cột (?sort=-createdAt,title) mà an toàn 100% trước SQL Injection.'"
        ],
        bg_color="ECFDF5",
        left_border="059669",
        border_color="A7F3D0",
        title_color=RGBColor(6, 95, 70)
    )

    # ==========================================================================
    # TAB 6: CULINARYBLOGDBCONTEXT.CS, QUERYCACHEBEHAVIOR.CS & AUDITLOGINTERCEPTOR.CS
    # ==========================================================================
    add_heading_2(doc, "TAB 6: File CulinaryBlogDbContext.cs (& QueryCacheBehavior.cs, AuditLogInterceptor.cs) – GIN Index Tiếng Việt Không Dấu, xmin Concurrency, Value Object & Redis Cache Pipeline")
    add_bullet(doc, "Vị trí chính xác trong thư mục mã nguồn: ", "• culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/CulinaryBlogDbContext.cs (587 dòng)\n• culinary-blog/src/backend/src/CulinaryBlog.Application/Behaviors/QueryCacheBehavior.cs (108 dòng)\n• culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/Interceptors/AuditLogInterceptor.cs (162 dòng)")
    add_bullet(doc, "Nhiệm vụ liên quan: ", "FR-BKE-002 (CQRS/MediatR Pipeline), FR-BKE-003 (SearchVector & GIN Index unaccent), Kiểm soát xung đột đồng thời xmin & Kiểm toán tự động JSONB.")
    add_para(
        doc,
        "Dưới đây là mã nguồn cấu hình Fluent API trong CulinaryBlogDbContext.cs cùng 2 pipeline tự động (Redis Caching & JSONB Audit Logging) có ghi chú giải thích trong từng dòng code:"
    )

    code_tab6_part1 = """// =========================================================================
// FILE 1: CulinaryBlog.Infrastructure/Persistence/CulinaryBlogDbContext.cs (Dòng 217 - 288)
// Cấu hình bảng Recipes: Concurrency Token xmin, SearchVector GIN Index, Value Object Nutrition & Soft Delete
// =========================================================================
// [1. KIỂM SOÁT XUNG ĐỘT ĐỒNG THỜI (OPTIMISTIC CONCURRENCY)]:
// Ánh xạ thuộc tính uint RowVersion vào cột hệ thống 'xmin' (Transaction ID) của PostgreSQL.
// Khi UPDATE, EF Core tự động kèm điều kiện WHERE "Id" = @p0 AND "xmin" = @p1. Nếu có người khác vừa sửa trước đó,
// xmin đã đổi -> cập nhật 0 dòng -> ném DbUpdateConcurrencyException -> trả về HTTP 409 Conflict!
entity.Property(x => x.RowVersion)
    .IsRowVersion();

// [2. CỘT TÍNH TOÁN TÌM KIẾM TOÀN VĂN TIẾNG VIỆT KHÔNG DẤU (STORED GENERATED COLUMN)]:
// Ghép nối 3 cột Title + Description + Instructions, đưa qua hàm unaccent() của PostgreSQL để khử dấu tiếng Việt
// (giúp gõ "pho bo" vẫn khớp với "Phở Bò"), sau đó chuyển thành vector từ vựng to_tsvector('simple', ...).
// Tham số stored: true giúp PostgreSQL tính sẵn và lưu vật lý vector này xuống đĩa ngay khi INSERT/UPDATE.
entity.Property(x => x.SearchVector)
    .HasComputedColumnSql(
        "to_tsvector('simple', unaccent(coalesce(\"Title\", '')) || ' ' || unaccent(coalesce(\"Description\", '')) || ' ' || unaccent(coalesce(\"Instructions\", '')))",
        stored: true)
    .Metadata.SetAfterSaveBehavior(Microsoft.EntityFrameworkCore.Metadata.PropertySaveBehavior.Ignore);

// [3. CHỈ MỤC ĐẢO GIN INDEX]: Đánh chỉ mục Generalized Inverted Index lên cột SearchVector -> Tốc độ tìm kiếm O(1)
entity.HasIndex(x => x.SearchVector)
    .HasMethod("GIN");

// [4. QUAN HỆ KHÓA NGOẠI AN TOÀN]: Dùng DeleteBehavior.Restrict cho Category và Author
// để ngăn việc xóa nhầm một Danh mục hoặc Đầu bếp làm mất toàn bộ các công thức nấu ăn thuộc về họ.
modelBuilder.Entity<Category>()
    .HasMany(x => x.Recipes).WithOne(x => x.Category).HasForeignKey(x => x.CategoryId)
    .OnDelete(DeleteBehavior.Restrict);

// [5. ÁNH XẠ VALUE OBJECT THEO DDD (OWNED ENTITY TYPE)]:
// Trải phẳng (Flatten) đối tượng NutritionInfo thành 6 cột số thập phân (Precision 8, Scale 2) ngay trong bảng Recipes,
// giúp đọc thông tin dinh dưỡng trong cùng 1 lần đọc bảng Recipes mà không tốn thêm phép JOIN sang bảng phụ.
entity.OwnsOne(x => x.Nutrition, nutrition =>
{
    nutrition.Property(x => x.Calories).HasColumnName("Nutrition_Calories").HasPrecision(8, 2);
    nutrition.Property(x => x.Protein).HasColumnName("Nutrition_Protein").HasPrecision(8, 2);
    nutrition.Property(x => x.Carbohydrates).HasColumnName("Nutrition_Carbohydrates").HasPrecision(8, 2);
    nutrition.Property(x => x.Fat).HasColumnName("Nutrition_Fat").HasPrecision(8, 2);
    nutrition.Property(x => x.Fiber).HasColumnName("Nutrition_Fiber").HasPrecision(8, 2);
    nutrition.Property(x => x.Sodium).HasColumnName("Nutrition_Sodium").HasPrecision(8, 2);
});

// [6. BỘ LỌC TRUY VẤN TOÀN CỤC (GLOBAL QUERY FILTER CHO SOFT DELETE)]:
// Tự động gắn mệnh đề WHERE NOT ("IsDeleted") vào mọi câu truy vấn SELECT trên bảng Recipes.
entity.HasQueryFilter(x => !x.IsDeleted);"""

    add_annotated_code_block(
        doc,
        code_tab6_part1,
        "culinary-blog/src/backend/src/CulinaryBlog.Infrastructure/Persistence/CulinaryBlogDbContext.cs (Dòng 217 – 288)",
        start_line=217
    )

    code_tab6_part2 = """// =========================================================================
// FILE 2 & 3 (BỔ TRỢ TAB 6): QueryCacheBehavior.cs & AuditLogInterceptor.cs
// Tự động hóa Caching Redis 7 (Cache-Aside) và Kiểm toán thay đổi dữ liệu JSONB Diff
// =========================================================================
// [A. MEDIATR CACHING PIPELINE - QueryCacheBehavior.cs (Dòng 41 - 107)]:
public async Task<TResponse> Handle(TRequest request, RequestHandlerDelegate<TResponse> next, CancellationToken cancellationToken)
{
    // [GIẢI THÍCH]: Chỉ áp dụng cache cho các Query kế thừa interface đánh dấu ICacheableQuery
    if (request is not ICacheableQuery cacheableRequest)
        return await next(); // Nếu là Command hoặc Query không cache -> Đi thẳng vào Handler

    if (cacheableRequest.BypassCache)
        return await next(); // Cho phép bỏ qua cache khi cần lấy dữ liệu tươi mới

    var cacheKey = cacheableRequest.CacheKey;

    // [BƯỚC 1 - CACHE HIT]: Kiểm tra trong Redis 7 trước khi chạm vào PostgreSQL
    var cachedResponse = await _cacheService.GetAsync<TResponse>(cacheKey, cancellationToken);
    if (cachedResponse is not null)
        return cachedResponse; // Trả về ngay từ RAM của Redis (~1-2ms), không tốn tải Database!

    // [BƯỚC 2 - CACHE MISS]: Chưa có trong Redis -> Gọi next() để Handler truy vấn từ PostgreSQL
    var response = await next();
    if (response is null) return response; // Không cache giá trị null

    // [BƯỚC 3 - GHI ĐÈ VÀO REDIS]: Lưu kết quả vào Redis kèm thời gian sống TTL (Time-To-Live)
    var ttl = cacheableRequest.CacheDuration ?? _cacheOptions.DefaultTtl;
    if (_cacheOptions.Enabled)
        await _cacheService.SetAsync(cacheKey, response, ttl, cancellationToken);

    return response;
}

// [B. EF CORE AUDIT LOG INTERCEPTOR - AuditLogInterceptor.cs (Dòng 53 - 79)]:
// Tự động chặn sự kiện SavingChangesAsync ngay trước khi EF Core commit xuống PostgreSQL
var changedEntries = context.ChangeTracker.Entries()
    .Where(IsAuditableEntry) // Chỉ theo dõi các thực thể nghiệp vụ (Recipe, Category...), bỏ qua bảng hệ thống
    .Where(entry => entry.State is EntityState.Added or EntityState.Modified or EntityState.Deleted)
    .ToList();

foreach (var entry in changedEntries)
{
    // Trích xuất từ điển các trường bị sửa đổi (đã tự động lọc bỏ các trường nhạy cảm như PasswordHash, TokenHash)
    var oldValues = entry.State == EntityState.Added   ? new() : GetValues(entry, useOriginalValues: true);
    var newValues = entry.State == EntityState.Deleted ? new() : GetValues(entry, useOriginalValues: false);

    // Tự động chèn bản ghi AuditLog với 2 cột JSONB OldValues và NewValues trong cùng 1 Transaction với dữ liệu chính!
    context.Set<AuditLog>().Add(new AuditLog
    {
        OccurredAtUtc = DateTimeOffset.UtcNow,
        ActorId = currentUserService.IsAuthenticated ? currentUserService.UserId : null,
        Action = GetAction(entry), // Nhận diện chính xác: "Added", "Modified", "SoftDeleted", "Deleted"
        EntityName = entry.Metadata.ClrType.Name,
        EntityId = GetEntityId(entry),
        OldValues = oldValues.Count == 0 ? null : JsonSerializer.Serialize(oldValues),
        NewValues = newValues.Count == 0 ? null : JsonSerializer.Serialize(newValues)
    });
}"""

    add_annotated_code_block(
        doc,
        code_tab6_part2,
        "QueryCacheBehavior.cs (Dòng 41–107) & AuditLogInterceptor.cs (Dòng 53–79)",
        start_line=41
    )

    add_callout_box(
        doc,
        "🎤 KỊCH BẢN TRẢ LỜI GIẢNG VIÊN KHI MỞ TAB 6 (CULINARYBLOGDBCONTEXT.CS & PIPELINES):",
        [
            "Câu chốt 30 giây: 'Thưa thầy, Tab 6 thể hiện cách em thiết kế tầng Persistence trên PostgreSQL 16. Thứ nhất, ở dòng 220–227, em kết hợp hàm unaccent() và to_tsvector() tạo cột tính toán lưu trữ vật lý SearchVector và đánh chỉ mục GIN Index, giúp tìm kiếm tiếng Việt không dấu đạt tốc độ O(1). Thứ hai, ở dòng 217 em dùng cột hệ thống xmin của PostgreSQL làm RowVersion để chống lỗi ghi đè đồng thời (Lost Update). Thứ ba, em áp dụng DDD Value Object qua OwnsOne(x => x.Nutrition) để trải phẳng 6 chỉ số dinh dưỡng ngay trong bảng Recipes. Ngoài ra, toàn bộ việc đọc/ghi Redis Cache và ghi nhật ký kiểm toán JSONB đều được em tự động hóa qua QueryCacheBehavior và AuditLogInterceptor.'"
        ],
        bg_color="ECFDF5",
        left_border="059669",
        border_color="A7F3D0",
        title_color=RGBColor(6, 95, 70)
    )

    # ==========================================================================
    # TAB 7: FRONTEND CORE - AXIOS.TS, ERROR-HANDLER.TS, LOGIN & ADMIN USERS PAGE
    # ==========================================================================
    add_heading_2(doc, "TAB 7: File src/frontend/src/lib/api/axios.ts (& error-handler.ts, login/page.tsx, dashboard/users/page.tsx) – Kiến Trúc Frontend, Silent Token Refresh Hàng Đợi Promise & Chuẩn Hóa Lỗi RFC 7807")
    add_bullet(doc, "Vị trí chính xác trong thư mục mã nguồn Frontend: ", "• culinary-blog/src/frontend/src/lib/api/axios.ts (271 dòng)\n• culinary-blog/src/frontend/src/lib/api/error-handler.ts (189 dòng)\n• culinary-blog/src/frontend/src/app/(auth)/login/page.tsx (360 dòng)\n• culinary-blog/src/frontend/src/app/(dashboard)/dashboard/users/page.tsx (878 dòng)")
    add_bullet(doc, "Nhiệm vụ liên quan: ", "FR-FTE-027 (Axios Client & Interceptors), FR-FTE-028 (Xử lý lỗi tập trung chuẩn RFC 7807), FR-FTE-029 (Silent Token Refresh Interceptor), FR-FTE-030..033 (Giao diện & tích hợp Auth), FR-FTE-044..045 (Trang Quản trị Người dùng Admin & Danh sách Tác giả).")
    add_para(
        doc,
        "Ở phía Frontend Next.js 16 (chiếm ~40% khối lượng công việc của bạn), Tab 7 là nơi kết nối khép kín toàn bộ cơ chế bảo mật Backend của bạn lên giao diện người dùng. Dưới đây là mã nguồn thực tế có ghi chú giải thích trong từng dòng code:"
    )

    code_tab7_part1 = """// =========================================================================
// FILE 1: culinary-blog/src/frontend/src/lib/api/axios.ts (Dòng 88 - 269)
// Request Interceptor (Bearer + X-Correlation-ID) & Response Interceptor (Silent Token Refresh Queue)
// =========================================================================
// [GIẢI THÍCH]: Khởi tạo 2 Axios Instance tách biệt:
// - apiClient: Dùng cho toàn bộ các lời gọi API nghiệp vụ (có gắn Interceptor tự động retry khi gặp lỗi 401).
// - rawApiClient: Instance thuần KHÔNG gắn interceptor retry, dùng riêng để gọi '/api/v1/auth/refresh-token' nhằm tránh vòng lặp vô tận!
export const apiClient = axios.create({ baseURL: API_BASE_URL, timeout: 15000 });
export const rawApiClient = axios.create({ baseURL: API_BASE_URL, timeout: 10000 });

// [BIẾN ĐIỀU PHỐI HÀNG ĐỢI SILENT REFRESH (CONCURRENCY LOCK & PROMISE QUEUE)]:
let isRefreshing = false; // Cờ khóa (Mutex Lock): Đảm bảo tại 1 thời điểm chỉ có DUY NHẤT 1 request gọi API refresh-token
let failedQueue: Array<{
  resolve: (token: string) => void;
  reject: (error: unknown) => void;
}> = []; // Hàng đợi FIFO lưu các requests đến cùng lúc khi Access Token vừa hết hạn

// [HÀM GIẢI PHÓNG HÀNG ĐỢI]: Khi đã lấy được newAccessToken, đánh thức toàn bộ các request đang chờ trong failedQueue
const processQueue = (error: unknown, token: string | null = null) => {
  failedQueue.forEach((prom) => {
    if (error) prom.reject(error);
    else if (token) prom.resolve(token);
  });
  failedQueue = []; // Xóa sạch hàng đợi sau khi đã giải phóng
};

// [1. REQUEST INTERCEPTOR (FR-FTE-027)]: Chạy tự động trước khi mọi HTTP Request rời khỏi trình duyệt
apiClient.interceptors.request.use((config: InternalAxiosRequestConfig) => {
  // Tự động sinh mã UUID gắn vào Header 'X-Correlation-ID' để đồng bộ truy vết log giữa Next.js và Serilog ở .NET 10
  if (!config.headers['X-Correlation-ID']) {
    config.headers['X-Correlation-ID'] = generateCorrelationId();
  }
  // Tự động trích xuất Access Token từ Zustand AuthStore gắn vào Header 'Authorization: Bearer <token>'
  const token = getStoredAccessToken();
  if (token && !config.headers.Authorization) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// [2. RESPONSE INTERCEPTOR - CƠ CHẾ SILENT TOKEN REFRESH (FR-FTE-029)]:
apiClient.interceptors.response.use(
  (response) => response, // Nếu HTTP 2xx -> Trả kết quả về ngay
  async (error: AxiosError) => {
    const originalRequest = error.config as InternalAxiosRequestConfig & { _retry?: boolean };
    if (!originalRequest || !error.response) return Promise.reject(error);

    const status = error.response.status;
    const requestUrl = originalRequest.url || '';
    // Không thực hiện Silent Refresh cho chính các endpoint đăng nhập / đăng ký / refresh-token
    const isAuthEndpoint = requestUrl.includes('/auth/login') || requestUrl.includes('/auth/refresh-token');

    // [PHÁT HIỆN ACCESS TOKEN HẾT HẠN]: Mã lỗi 401 Unauthorized và request này chưa từng retry
    if (status === 401 && !originalRequest._retry && !isAuthEndpoint) {
      // [TRƯỜNG HỢP A - ĐANG CÓ TIẾN TRÌNH REFRESH CHẠY]:
      // Nếu trang web gọi 5 API cùng lúc và cả 5 đều bị 401, request đầu tiên sẽ bật isRefreshing = true.
      // 4 request còn lại đi vào nhánh này và nằm chờ trong hàng đợi Promise (failedQueue)!
      // Nhờ vậy hệ thống KHÔNG gọi API refresh-token 5 lần (tránh kích hoạt nhầm Token Theft Detection ở Backend)!
      if (isRefreshing) {
        return new Promise((resolve, reject) => {
          failedQueue.push({
            resolve: (newToken: string) => {
              originalRequest.headers.Authorization = `Bearer ${newToken}`;
              resolve(apiClient(originalRequest)); // Tự động chạy lại request với token mới
            },
            reject: (err: unknown) => reject(err),
          });
        });
      }

      // [TRƯỜNG HỢP B - REQUEST ĐẦU TIÊN PHÁT HIỆN 401]: Bật khóa isRefreshing = true
      originalRequest._retry = true;
      isRefreshing = true;
      const refreshToken = getStoredRefreshToken();

      try {
        // Gọi ngầm API xoay vòng token bằng rawApiClient
        const refreshResponse = await rawApiClient.post('/api/v1/auth/refresh-token', { refreshToken });
        const { accessToken: newAccessToken, refreshToken: newRefreshToken, user } = refreshResponse.data;

        // Cập nhật cặp AccessToken + RefreshToken mới vào Zustand Store & LocalStorage
        useAuthStore.getState().setSession({
          accessToken: newAccessToken,
          refreshToken: newRefreshToken,
          user: (user as any) || useAuthStore.getState().user,
        });

        // Gắn Access Token mới vào request đầu tiên và giải phóng toàn bộ hàng đợi failedQueue!
        originalRequest.headers.Authorization = `Bearer ${newAccessToken}`;
        processQueue(null, newAccessToken);
        return apiClient(originalRequest); // Replay request ban đầu thành công mà người dùng không hề hay biết!
      } catch (refreshError) {
        // Nếu Refresh Token cũng đã hết hạn hoặc bị thu hồi -> Hủy hàng đợi, xóa Session và chuyển về trang /login
        processQueue(refreshError, null);
        useAuthStore.getState().clearSession();
        window.location.href = `/login?session_expired=true&callbackUrl=${encodeURIComponent(window.location.pathname)}`;
        return Promise.reject(refreshError);
      } finally {
        isRefreshing = false; // Mở khóa sau khi hoàn tất
      }
    }
    return Promise.reject(error);
  }
);"""

    add_annotated_code_block(
        doc,
        code_tab7_part1,
        "culinary-blog/src/frontend/src/lib/api/axios.ts (Dòng 88 – 269)",
        start_line=88
    )

    code_tab7_part2 = """// =========================================================================
// FILE 2 & 3 (BỔ TRỢ TAB 7): error-handler.ts & dashboard/users/page.tsx
// Bóc tách lỗi chuẩn RFC 7807 ProblemDetails & Quản trị Phân quyền / Khóa tài khoản
// =========================================================================
// [A. CHUẨN HÓA LỖI RFC 7807 PROBLEM DETAILS - src/lib/api/error-handler.ts (Dòng 55 - 129)]:
// Tự động đọc cấu trúc JSON ProblemDetails từ Backend ({ status, title, detail, errors })
const errorsDict = (data && 'errors' in data && typeof data.errors === 'object')
  ? (data.errors as Record<string, string[]>) : undefined;

// Bóc tách lỗi Validation theo từng ô nhập liệu (fieldErrors) để gắn trực tiếp dưới từng ô Input trên Form
const fieldErrors: Record<string, string> = {};
if (errorsDict) {
  for (const [key, messages] of Object.entries(errorsDict)) {
    if (messages && messages.length > 0) fieldErrors[key] = messages[0];
  }
}
// Đọc Header 'Retry-After' khi bị chặn bởi Rate Limiting (HTTP 429 Too Many Requests)
if (statusCode === 429 && headers?.['retry-after']) {
  retryAfterSeconds = parseInt(String(headers['retry-after']), 10);
}

// [B. TRANG QUẢN TRỊ NGƯỜI DÙNG CHO ADMIN - src/app/(dashboard)/dashboard/users/page.tsx (Dòng 163 - 241)]:
// 1. Xử lý Phân quyền RBAC (PUT /api/v1/users/{id}/role):
const handleConfirmRoleChange = async (e: React.FormEvent) => {
  e.preventDefault();
  // [CHỐT CHẶN AN TOÀN]: Ngăn Quản trị viên tự hạ quyền Admin của chính tài khoản mình đang đăng nhập
  if (isCurrentUser(roleModalUser) && selectedRole !== 'Admin') {
    addToast('error', 'Quản trị viên không thể tự hạ quyền Admin của chính mình.');
    return;
  }
  const updated = await userService.updateUserRole(roleModalUser.id, { role: selectedRole }, token);
  setUsers((prev) => prev.map((item) => (item.id === updated.id ? updated : item)));
};

// 2. Xử lý Khóa / Mở khóa tài khoản & Thu hồi toàn bộ phiên tức thì (PUT /api/v1/users/{id}/status):
const handleConfirmStatusChange = async (e: React.FormEvent) => {
  e.preventDefault();
  const targetIsActive = !statusModalUser.isActive;
  // [CHỐT CHẶN AN TOÀN]: Ngăn Quản trị viên tự khóa tài khoản của chính mình
  if (!targetIsActive && isCurrentUser(statusModalUser)) {
    addToast('error', 'Quản trị viên không thể tự khóa tài khoản của chính mình.');
    return;
  }
  // Gọi xuống Backend: Khóa tài khoản đồng thời thu hồi (IsRevoked = true) toàn bộ RefreshTokens của User đó!
  const updated = await userService.updateUserStatus(statusModalUser.id, {
    isActive: targetIsActive,
    lockoutDays: targetIsActive ? null : lockoutDays,
    reason: targetIsActive ? null : lockReason.trim() || 'Vi phạm quy định cộng đồng',
  }, token);
  setUsers((prev) => prev.map((item) => (item.id === updated.id ? updated : item)));
};"""

    add_annotated_code_block(
        doc,
        code_tab7_part2,
        "src/lib/api/error-handler.ts (Dòng 55–129) & src/app/(dashboard)/dashboard/users/page.tsx (Dòng 163–241)",
        start_line=55
    )

    add_callout_box(
        doc,
        "🎤 KỊCH BẢN TRẢ LỜI GIẢNG VIÊN KHI MỞ TAB 7 (AXIOS.TS & CÁC FILE FRONTEND CỦA NHẤT MINH):",
        [
            "Câu chốt 30 giây: 'Thưa thầy, ở phần Frontend em đảm nhận tầng hạ tầng gọi API trong axios.ts, error-handler.ts cùng luồng màn hình Đăng nhập/Đăng ký và Quản trị Người dùng. Điểm kỹ thuật đắt giá nhất trong axios.ts (dòng 110–264) là cơ chế Silent Token Refresh sử dụng khóa Mutex isRefreshing và hàng đợi Promise failedQueue. Khi một trang gọi đồng thời nhiều API mà Access Token vừa hết hạn (trả về 401), chỉ có duy nhất request đầu tiên gọi xuống /api/v1/auth/refresh-token, còn các request khác được xếp vào failedQueue. Việc này vừa giúp người dùng không bị văng ra khỏi màn hình, vừa ngăn chặn lỗi Race Condition gửi nhiều request refresh cùng một token cũ (vốn sẽ kích hoạt cơ chế Token Theft Detection ở Backend).'"
        ],
        bg_color="ECFDF5",
        left_border="059669",
        border_color="A7F3D0",
        title_color=RGBColor(6, 95, 70)
    )
    doc.add_page_break()


def build_part_2_all_review_questions(doc):
    add_heading_1(doc, "PHẦN II – TỔNG HỢP TOÀN BỘ BỘ CÂU HỎI ÔN TẬP & PHẢN BIỆN ĐỒ ÁN (GỘP ĐẦY ĐỦ 50 CÂU ÔN TẬP + 12 CÂU HỎI XOÁY NHÓM TRƯỞNG)")
    add_para(
        doc,
        "Phần này gộp trọn vẹn toàn bộ hệ thống câu hỏi ôn tập đã được đối chiếu 100% với mã nguồn thực tế của dự án Culinary Blog, giúp bạn chỉ cần in và cầm duy nhất 1 cuốn tài liệu này vào phòng bảo vệ là tra cứu được cả 7 Tab Code lẫn mọi câu hỏi của Giảng viên."
    )

    with open(r"C:\Users\admin\.gemini\antigravity\brain\9b9cdd9e-8704-4d25-b492-42f59b703114\scratch\raw_questions.json", "r", encoding="utf-8") as f:
        raw_qs = json.load(f)

    # 2.1. Bảng Ma trận Tra cứu Cấp tốc 50 câu hỏi (Cheat-Sheet 5 giây)
    add_heading_2(doc, "2.1. Bảng Ma Trận Tra Cứu Cấp Tốc 50 Câu Hỏi (Từ Khóa Chốt Hạ Trong 5 Giây)")
    matrix_headers = ["Mã Câu", "Chủ đề", "Câu hỏi tóm tắt", "Từ khóa cốt lõi để trả lời ngay (5 giây)"]
    matrix_rows = []

    for q in raw_qs[:20]:
        qid = q["id"]
        meta = ACCURATE_META[qid]
        short_q = q["title"].split("\n")[0]
        if len(short_q) > 85:
            short_q = short_q[:82] + "..."
        key_ans = meta["fast_answer"][0]
        matrix_rows.append([f"Phần I - Câu {qid:02d}", meta["category"], short_q, key_ans])

    for q in raw_qs[20:26]:
        qid = q["id"]
        meta = ACCURATE_META_PART2_3[qid]
        short_q = q["title"].split("\n")[0]
        if len(short_q) > 85:
            short_q = short_q[:82] + "..."
        key_ans = meta["fast_answer"][0]
        matrix_rows.append([f"Phần II - Mục {qid-20}", meta["category"], short_q, key_ans])

    for q in raw_qs[26:35]:
        qid = q["id"]
        meta = ACCURATE_META_PART2_3[qid]
        short_q = q["title"].split("\n")[0]
        if len(short_q) > 85:
            short_q = short_q[:82] + "..."
        key_ans = meta["fast_answer"][0]
        matrix_rows.append([f"Phần III - Câu {qid-26:02d}", meta["category"], short_q, key_ans])

    for eq in EXTRA_15_HARD_QUESTIONS:
        eq_num = eq["id"] - 35
        short_q = eq["question"]
        if len(short_q) > 85:
            short_q = short_q[:82] + "..."
        matrix_rows.append([f"Mở rộng {eq_num:02d}", eq["category"], short_q, eq["fast_answer"][0]])

    add_custom_table(doc, matrix_headers, matrix_rows, title="Ma trận Tra cứu Cấp tốc 50 Câu hỏi Ôn tập & Dự đoán")

    # 2.2. Phần I Đề cương gốc: 20 Câu hỏi Lý thuyết (Câu 1 -> Câu 20)
    add_heading_1(doc, "PHẦN II.A – TRẢ LỜI CHI TIẾT 20 CÂU HỎI LÝ THUYẾT TRONG ĐỀ CƯƠNG (CÂU 1 – CÂU 20)")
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
            detailed_answers=q.get("answers", []),
            references=q.get("references", [])
        )

    # 2.3. Phần II Đề cương gốc: Báo cáo và Giải thích Mã nguồn
    add_heading_1(doc, "PHẦN II.B – BÁO CÁO VÀ GIẢI THÍCH MÃ NGUỒN TRONG ĐỀ CƯƠNG (MỤC 1, 2, 3a, 3b-3c, 3d, 3e)")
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
            detailed_answers=q.get("answers", []),
            references=q.get("references", [])
        )

    # 2.4. Phần III Đề cương gốc: Giải quyết Vấn đề & Thiết kế Tính năng mới (Câu 1 -> Câu 9)
    add_heading_1(doc, "PHẦN II.C – GIẢI QUYẾT VẤN ĐỀ & THIẾT KẾ TÍNH NĂNG MỚI (CÂU 1 – CÂU 9)")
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
            detailed_answers=q.get("answers", []),
            references=q.get("references", [])
        )

    # 2.5. Dự đoán 15 Câu hỏi Khó & Phản biện Nâng cao Ngoài đề
    add_heading_1(doc, "PHẦN II.D – DỰ ĐOÁN 15 CÂU HỎI KHÓ & PHẢN BIỆN NÂNG CAO NGOÀI ĐỀ (CÂU MỞ RỘNG 01 – 15)")
    for eq in EXTRA_15_HARD_QUESTIONS:
        render_question_card(
            doc,
            heading_text=eq["heading"],
            full_question_text=eq["question"],
            category_badge=eq["category"],
            fast_answer_list=eq["fast_answer"],
            comparison_table_dict=eq.get("comparison_table", None),
            detailed_answers=eq.get("answers", []),
            references=eq.get("references", [])
        )

    # 2.6. Bộ 12 Câu hỏi Phản biện Chuyên sâu Dành riêng cho Nhóm trưởng Nguyễn Nhất Minh
    add_heading_1(doc, "PHẦN II.E – BỘ 12 CÂU HỎI PHẢN BIỆN CHUYÊN SÂU HỘI ĐỒNG HAY HỎI RIÊNG NHÓM TRƯỞNG NGUYỄN NHẤT MINH")
    from generate_leader_report_v2 import build_section_6 as build_leader_12_qas
    # Gọi trực tiếp danh sách 12 câu hỏi xoáy của nhóm trưởng
    leader_qas = [
        (
            "Câu Nhóm Trưởng 01: Tại sao trong Program.cs (Tab 1), em đăng ký SoftDeleteInterceptor đứng trước AuditLogInterceptor? Nếu đảo ngược thứ tự hai Interceptor này thì điều gì xảy ra?",
            "Dạ thưa Thầy/Cô, thứ tự này được em tính toán có chủ đích. Khi gọi dbContext.Recipes.Remove(recipe), trạng thái ban đầu của thực thể là EntityState.Deleted. Nhờ SoftDeleteInterceptor chạy trước, nó chuyển trạng thái thực thể sang EntityState.Modified và gán thuộc tính IsDeleted = true, UpdatedAt = UtcNow. Ngay sau đó, khi AuditLogInterceptor chạy, nó sẽ ghi nhận được chính xác cả sự thay đổi của trường IsDeleted (từ false sang true, hành động 'SoftDeleted') vào bản ghi JSONB Diff. Nếu đặt ngược lại, AuditLogInterceptor sẽ tưởng đây là lệnh xóa vật lý hoàn toàn trước khi SoftDelete kịp can thiệp."
        ),
        (
            "Câu Nhóm Trưởng 02: Trong CulinaryBlogDbContext.cs (Tab 6), bảng Recipes vừa có Unique Index trên cột Slug, vừa có Global Query Filter (HasQueryFilter(x => !x.IsDeleted)). Nếu một món ăn có slug 'pho-bo' bị xóa mềm, sau đó tác giả tạo lại món mới cũng tên 'Phở bò', hệ thống xử lý thế nào?",
            "Dạ, đây là bài toán kinh điển khi kết hợp Soft Delete và Unique Constraint. Nếu Unique Index trong PostgreSQL là index toàn cục, bản ghi 'pho-bo' đã xóa mềm (IsDeleted = true) vẫn chiếm giữ slug đó trong index. Trong dự án, khi tạo hoặc cập nhật công thức, hàm kiểm tra trùng lặp Slug sẽ kiểm tra sự tồn tại của slug; nếu trùng, hệ thống ném RecipeSlugConflictException (trả về HTTP 409 Conflict) hoặc gắn hậu tố định danh, và ở mức CSDL PostgreSQL có thể tối ưu bằng Partial Unique Index: CREATE UNIQUE INDEX ... WHERE \"IsDeleted\" = FALSE."
        ),
        (
            "Câu Nhóm Trưởng 03: Trong RefreshTokenCommandHandler.cs (Tab 3), tại sao em lưu TokenHash (băm SHA-256) của Refresh Token vào cơ sở dữ liệu mà không lưu chuỗi Refresh Token gốc?",
            "Dạ, Refresh Token có giá trị tương đương mật khẩu dài hạn (7 ngày). Nếu lưu chuỗi Refresh Token dạng văn bản thuần (plain text) trong DB, khi xảy ra sự cố lộ bản sao lưu CSDL hoặc lỗi SQL Injection đọc dữ liệu, kẻ tấn công có thể lấy thẳng Refresh Token trong bảng để chiếm quyền tài khoản của mọi người dùng. Khi băm một chiều bằng SHA-256 (RefreshToken.ComputeHash), chuỗi gốc chỉ tồn tại ở phía Client; kẻ tấn công dù đọc được bảng RefreshTokens cũng không thể dịch ngược từ mã băm SHA-256 ra chuỗi token gốc."
        ),
        (
            "Câu Nhóm Trưởng 04: Điều gì xảy ra nếu dịch vụ Redis Cache bị sập hoặc mất kết nối trong khi ứng dụng đang chạy? Các API có bị lỗi HTTP 500 hàng loạt không?",
            "Dạ không ạ. Trong file RedisCacheService.cs, em đã thiết kế cơ chế chịu lỗi (Fault Tolerance / Graceful Degradation): toàn bộ các lời gọi _cache.GetStringAsync, SetStringAsync và RemoveAsync đều được bọc trong khối try-catch bắt mọi ngoại lệ kết nối. Khi Redis gặp sự cố, hệ thống chỉ ghi LogWarning qua Serilog và trả về default (coi như Cache Miss), giúp QueryCacheBehavior (Tab 6) tự động chuyển tiếp request xuống truy vấn trực tiếp từ PostgreSQL. Hệ thống chỉ chậm hơn vài mili-giây chứ tuyệt đối không bị gián đoạn dịch vụ."
        ),
        (
            "Câu Nhóm Trưởng 05: Tại sao trong Program.cs (Tab 1), em phải tách riêng /health/live và /health/ready mà không gộp chung vào một endpoint /health duy nhất?",
            "Dạ, trong môi trường điều phối container (Docker / Kubernetes), Liveness Probe (/health/live) dùng để kiểm tra xem tiến trình .NET có bị treo (deadlock) hay không để quyết định KHỞI ĐỘNG LẠI container; còn Readiness Probe (/health/ready) dùng để kiểm tra xem ứng dụng cùng các phụ thuộc (như PostgreSQL DatabaseHealthCheck) đã sẵn sàng xử lý truy vấn chưa để quyết định ĐIỀU HƯỚNG TRAFFIC vào. Nếu gộp chung làm một, khi Database bị quá tải phản hồi chậm, Liveness Probe sẽ tưởng ứng dụng bị treo và liên tục khởi động lại toàn bộ các container API, gây ra hiệu ứng sập dây chuyền (Cascading Failure)."
        ),
        (
            "Câu Nhóm Trưởng 06: Trong RecipeRepository.cs (Tab 5), việc dùng .AsSplitQuery() giúp chống Cartesian Explosion, nhưng nó có đánh đổi (trade-off) gì không?",
            "Dạ có ạ. Khi dùng Single Query (JOIN), toàn bộ dữ liệu cha và con được đọc trong cùng một câu lệnh SQL nên đảm bảo tính nhất quán tại một thời điểm (Statement-level Snapshot). Khi dùng .AsSplitQuery(), EF Core tách thành 4 câu lệnh SELECT riêng biệt gửi tuần tự tới PostgreSQL. Nếu đúng vào mili-giây giữa câu SELECT thứ nhất và câu SELECT thứ hai có một giao tác khác sửa đổi các bước nấu của món ăn đó, dữ liệu ghép lại có thể lệch nhịp nhỏ. Tuy nhiên với đặc thù bài viết ẩm thực ít khi bị nhiều người sửa cùng một mili-giây, việc giảm 90% dữ liệu dư thừa của AsSplitQuery mang lại lợi ích hiệu năng vượt trội hơn rất nhiều."
        ),
        (
            "Câu Nhóm Trưởng 07: Trong RateLimitingExtensions.cs, tại sao em dùng TokenBucketLimiter cho Global API nhưng lại dùng FixedWindowLimiter cho endpoint Login?",
            "Dạ, vì hành vi sử dụng của hai luồng này hoàn toàn khác nhau. Khi người dùng lướt trang chủ hoặc trang khám phá món ăn, trình duyệt thường tải đồng thời 5–10 requests cùng lúc (danh mục, danh sách món, thông tin cá nhân) rồi sau đó người dùng dừng lại đọc bài. Thuật toán Token Bucket (200 tokens/phút) cho phép đáp ứng mượt mà các đợt truy cập dồn dập ngắn hạn (burst traffic) này. Ngược lại, với hành động Đăng nhập (/api/v1/auth/login), người dùng thật không bao giờ bấm đăng nhập quá 5 lần trong 1 phút; do đó dùng Fixed Window (khóa cứng tối đa 5 lần/phút, QueueLimit = 0) sẽ chặn đứng ngay lập tức các công cụ Brute-force dò mật khẩu."
        ),
        (
            "Câu Nhóm Trưởng 08: Trong QueryableExtensions.cs (Tab 5), tại sao em phải dùng Expression Trees (Expression.Call) để viết hàm ApplySort mà không dùng câu lệnh switch-case hoặc nối chuỗi SQL?",
            "Dạ, nếu nối chuỗi SQL trực tiếp (ORDER BY + sortParam) sẽ dẫn tới lỗ hổng SQL Injection nghiêm trọng. Còn nếu dùng switch-case thủ công thì với mỗi bảng có 6–8 cột, lại phải viết hàng chục nhánh if/else cho cả OrderBy rồi ThenBy (sắp xếp đa cột như ?sort=-createdAt,title). Việc kết hợp kiểm tra danh sách trắng (allowedFields) với việc dựng cây biểu thức động Expression.Call(typeof(Queryable), \"OrderBy\"/\"ThenBy\", ...) giúp hàm ApplySort<T> dùng chung được cho mọi Entity trong hệ thống, an toàn 100% trước SQL Injection và được EF Core dịch thẳng sang câu lệnh SQL chuẩn."
        ),
        (
            "Câu Nhóm Trưởng 09: Trong file axios.ts ở Frontend (Tab 7), điều gì sẽ xảy ra nếu em KHÔNG dùng biến khóa isRefreshing và hàng đợi failedQueue khi xử lý lỗi 401?",
            "Dạ, đây là điểm mấu chốt nối liền Tab 7 (Frontend) và Tab 3 (Backend)! Khi người dùng mở trang Dashboard, trình duyệt gửi đồng thời 3 requests (lấy profile, lấy danh sách món, lấy danh mục). Nếu Access Token vừa hết hạn, cả 3 requests đều nhận lỗi 401 cùng lúc. Nếu không có khóa isRefreshing và hàng đợi failedQueue trong axios.ts, cả 3 requests sẽ cùng gửi 3 lệnh POST /api/v1/auth/refresh-token mang cùng một Refresh Token cũ lên Server. Request thứ nhất thành công và đánh dấu token cũ IsUsed = true; ngay lập tức Request thứ hai và thứ ba đến sau sẽ bị RefreshTokenCommandHandler (Tab 3) coi là hành vi tái sử dụng token (Token Theft Detection) và thu hồi toàn bộ phiên đăng nhập của người dùng! Nhờ có failedQueue, chỉ có đúng 1 request đi làm mới token, các request còn lại chờ nhận token mới rồi chạy tiếp an toàn."
        ),
        (
            "Câu Nhóm Trưởng 10: Tại sao trong CulinaryBlogDbContext.cs (Tab 6), quan hệ giữa Category -> Recipes và Author -> Recipes để OnDelete(DeleteBehavior.Restrict), trong khi Recipe -> Steps/Ingredients/Images lại để OnDelete(DeleteBehavior.Cascade)?",
            "Dạ, vì Steps, Ingredients và Images là các thực thể phụ thuộc hoàn toàn vào vòng đời của một Recipe (Aggregate Root trong DDD): khi một công thức bị xóa vĩnh viễn thì các bước làm và nguyên liệu của riêng nó không còn ý nghĩa tồn tại độc lập nên dùng Cascade. Ngược lại, Category và Author là các thực thể độc lập: không được phép xóa một Danh mục hoặc một Tác giả mà làm mất luôn hàng chục công thức món ăn thuộc danh mục đó, nên bắt buộc phải dùng Restrict để PostgreSQL chặn lại nếu còn bài viết tham chiếu."
        ),
        (
            "Câu Nhóm Trưởng 11: Khi Admin bấm khóa một tài khoản trên trang /dashboard/users (Tab 7), làm sao hệ thống ngăn chặn người dùng đó tiếp tục thao tác nếu Access Token của họ vẫn còn hạn 15 phút?",
            "Dạ, nhóm xử lý đồng bộ ở cả 2 lớp: Thứ nhất, ngay khi Admin khóa tài khoản, UpdateUserStatusCommandHandler đặt LockoutEnd = DateTimeOffset.MaxValue và quét bảng RefreshTokens thu hồi toàn bộ Refresh Token của user đó (IsRevoked = true) để họ không thể gia hạn phiên. Thứ hai, đối với các thao tác nhạy cảm và tại bước kiểm tra phiên, hệ thống kiểm tra trạng thái user.IsLockedOut; đồng thời khi phiên được kiểm tra hoặc làm mới trong RefreshTokenCommandHandler (Tab 3, dòng 81), nếu user.IsLockedOut == true sẽ lập tức ném ForbiddenAccessException (HTTP 403) và đẩy người dùng ra màn hình đăng nhập."
        ),
        (
            "Câu Nhóm Trưởng 12: Với tư cách là Nhóm trưởng, em rút ra bài học kỹ thuật lớn nhất gì sau khi điều phối 4 thành viên hoàn thành dự án Culinary Blog?",
            "Dạ, bài học lớn nhất em tâm đắc là giá trị của việc thiết lập Kiến trúc Sạch (Clean Architecture), Quy ước Hợp đồng API (Chuẩn hóa lỗi RFC 7807 ProblemDetails & DTO) và Kiểm thử Tự động ngay từ những tuần đầu tiên. Nhờ có ranh giới 4 tầng rõ ràng ở Backend, lớp Interceptor tập trung ở Frontend và bộ 71 bài test tự động bảo vệ, khi 4 thành viên cùng phát triển song song cả .NET 10 và Next.js 16, nhóm em phát hiện sớm được mọi lỗi lệch kiểu dữ liệu hoặc lỗi phân quyền ngay khi chạy test mà không làm ảnh hưởng đến các tính năng đã hoàn thành."
        )
    ]

    for q_idx, (q_title, q_ans) in enumerate(leader_qas, start=1):
        add_heading_2(doc, f"Câu Hỏi Phản Biện Nhóm Trưởng {q_idx:02d}")
        add_callout_box(
            doc,
            "❓ " + q_title,
            [q_ans],
            bg_color="EFF6FF",
            left_border="1E3A8A",
            border_color="BFDBFE",
            title_color=RGBColor(30, 58, 138)
        )


def main():
    doc = create_master_doc()
    build_cover_and_directory_map(doc)
    build_part_1_tabs_1_to_4(doc)
    build_part_1_tabs_5_to_7(doc)
    build_part_2_all_review_questions(doc)

    output_paths = [
        r"D:\PTUDWEBNC_Nhom14\HO_SO_7_TAB_CODE_CHINH_VA_ON_TAP_NHAT_MINH.docx",
        r"C:\Users\admin\.gemini\antigravity\brain\9b9cdd9e-8704-4d25-b492-42f59b703114\HO_SO_7_TAB_CODE_CHINH_VA_ON_TAP_NHAT_MINH.docx"
    ]
    for path in output_paths:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        doc.save(path)
        print(f"Successfully generated master DOCX: {path}")


if __name__ == "__main__":
    main()
