import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def set_table_borders(table, color="D1D5DB", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'  <w:insideV w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def build_master_report():
    doc = docx.Document()

    # Thiết lập lề trang chuẩn 2.0 cm (0.8 inch)
    for s in doc.sections:
        s.top_margin = Inches(0.8)
        s.bottom_margin = Inches(0.8)
        s.left_margin = Inches(0.8)
        s.right_margin = Inches(0.8)

    # Đặt font chữ mặc định Times New Roman
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(11)
    font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

    # ========================================================
    # TIÊU NGỮ VÀ TIÊU ĐỀ BÁO CÁO TỔNG KẾT
    # ========================================================
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_after = Pt(2)
    r1 = p_inst.add_run("TRƯỜNG ĐẠI HỌC KHOA HỌC TỰ NHIÊN - ĐHQG-HCM\n")
    r1.bold = True
    r1.font.size = Pt(11.5)
    r1.font.color.rgb = RGBColor(0x37, 0x41, 0x51)
    r2 = p_inst.add_run("KHOA CÔNG NGHỆ THÔNG TIN - BỘ MÔN CÔNG NGHỆ PHẦN MỀM")
    r2.bold = True
    r2.font.size = Pt(11)
    r2.font.color.rgb = RGBColor(0x4B, 0x55, 0x63)

    p_div = doc.add_paragraph()
    p_div.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_div.paragraph_format.space_after = Pt(10)
    r_div = p_div.add_run("❖  ❖  ❖")
    r_div.font.size = Pt(9)
    r_div.font.color.rgb = RGBColor(0x9C, 0xA3, 0xAF)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(4)
    r_t1 = p_title.add_run("BÁO CÁO TỔNG KẾT BÀI TẬP LAB 01 - LAB 08\n")
    r_t1.bold = True
    r_t1.font.size = Pt(16)
    r_t1.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A) # Deep Navy

    r_t2 = p_title.add_run("MÔN HỌC: PHÁT TRIỂN ỨNG DỤNG WEB NÂNG CAO\n")
    r_t2.bold = True
    r_t2.font.size = Pt(13)
    r_t2.font.color.rgb = RGBColor(0x11, 0x18, 0x27)

    r_t3 = p_title.add_run("Đề tài: Nền tảng Chia sẻ & Khám phá Công thức Ẩm thực Trực tuyến (Culinary Blog)\n")
    r_t3.italic = True
    r_t3.font.size = Pt(12)
    r_t3.font.color.rgb = RGBColor(0x37, 0x41, 0x51)

    r_t4 = p_title.add_run("(Tổng hợp toàn bộ quá trình thực hiện và tích hợp mã nguồn thành sản phẩm chính)")
    r_t4.italic = True
    r_t4.font.size = Pt(10.5)
    r_t4.font.color.rgb = RGBColor(0x6B, 0x72, 0x80)

    # Bảng thông tin nhóm 14
    info_table = doc.add_table(rows=5, cols=4)
    info_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(info_table, color="E5E7EB", sz="4")

    headers_info = [
        ("STT", "Họ và tên", "MSSV", "Vai trò đảm nhiệm chính trong đồ án"),
        ("1", "Nguyễn Nhất Minh", "2312690", "Trưởng nhóm, Backend Architecture, Security, User Admin"),
        ("2", "Bùi Trung Hiếu", "2312611", "Frontend Lead, Recipe Wizard, Status Lifecycle, Cooking Mode"),
        ("3", "Phan Thanh Huy", "2312634", "DevOps, Audit Logging Interceptor, Automated Testing"),
        ("4", "Nguyễn Thế Khải", "2312640", "Database & Infrastructure, MinIO S3 Storage, Category Admin"),
    ]

    col_widths = [Inches(0.6), Inches(2.2), Inches(1.2), Inches(2.8)]
    for r_idx, row_data in enumerate(headers_info):
        row = info_table.rows[r_idx]
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.width = col_widths[c_idx]
            set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            if r_idx == 0:
                set_cell_background(cell, "1E3A8A")
                r.bold = True
                r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            else:
                if c_idx in [0, 2]:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                if r_idx % 2 == 1:
                    set_cell_background(cell, "F9FAFB")

    # ========================================================
    # PHẦN I: GIỚI THIỆU TỔNG QUAN HỆ THỐNG VÀ TIẾN TRÌNH TÍCH HỢP
    # ========================================================
    h1 = doc.add_paragraph()
    h1.paragraph_format.space_before = Pt(16)
    h1.paragraph_format.space_after = Pt(4)
    rh1 = h1.add_run("I. TỔNG QUAN DỰ ÁN VÀ TIẾN TRÌNH TÍCH HỢP HỆ THỐNG")
    rh1.bold = True
    rh1.font.size = Pt(13)
    rh1.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    p_intro = doc.add_paragraph()
    p_intro.paragraph_format.space_after = Pt(6)
    p_intro.add_run(
        "Hệ thống Culinary Blog là nền tảng trực tuyến phục vụ cộng đồng ẩm thực, cho phép các đầu bếp và người dùng "
        "chia sẻ, khám phá, tìm kiếm và tương tác với các công thức nấu ăn chuyên nghiệp. Dự án được triển khai xuyên suốt "
        "qua 8 bài Lab theo phương pháp luận phát triển phần mềm hiện đại, tuân thủ nghiêm ngặt tài liệu đặc tả SRS v1.0.0 "
        "và các tiêu chuẩn kỹ thuật cao cấp trong phát triển ứng dụng Web nâng cao."
    )

    p_arch_title = doc.add_paragraph()
    p_arch_title.paragraph_format.space_before = Pt(4)
    p_arch_title.paragraph_format.space_after = Pt(2)
    r_at = p_arch_title.add_run("1. Kiến trúc kỹ thuật tổng thể (Architecture Stack):")
    r_at.bold = True

    arch_items = [
        ("Backend (.NET 10 Minimal APIs):", "Xây dựng theo mô hình Clean Architecture gồm 4 tầng (Domain, Application, Infrastructure, API). Áp dụng triệt để CQRS Pattern với MediatR, FluentValidation, Global Exception Handler chuẩn RFC 7807 ProblemDetails, và Entity Framework Core 10."),
        ("Frontend (Next.js 16 App Router):", "Xây dựng trên nền tảng React 19, TypeScript, Tailwind CSS, shadcn/ui. Quản lý trạng thái bằng Zustand Store, đồng bộ dữ liệu máy chủ bằng TanStack Query v5, kết nối HTTP qua Axios Client tích hợp Silent Token Refresh Interceptor."),
        ("Cơ sở dữ liệu & Tìm kiếm (PostgreSQL 16):", "Cấu hình chỉ mục GIN Index trên cột SearchVector kết hợp extension unaccent của PostgreSQL, hỗ trợ tìm kiếm toàn văn (Full-Text Search) không dấu siêu nhanh, tối ưu hóa truy vấn với AsSplitQuery và Execution Plan."),
        ("Bộ nhớ đệm & Bảo mật (Redis 7 & JWT Identity):", "Lưu trữ phiên xác thực, quản lý Refresh Token Rotation SHA-256, phát hiện xâm nhập Token Theft Detection, phân quyền đa tầng (RBAC, Policy-based, Resource-based Authorization chống lỗ hổng BOLA/OWASP API1)."),
        ("Lưu trữ Đối tượng & Nhật ký (MinIO S3 & Audit Logging):", "Hệ thống lưu trữ ảnh MinIO tương thích chuẩn AWS S3 API kèm fallback cục bộ; cơ chế Audit Logging Interceptor tự động ghi nhận nhật ký thêm/sửa/xóa và diff chi tiết dạng JSONB."),
    ]

    for label, desc in arch_items:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.left_indent = Inches(0.2)
        r_l = p.add_run(f"• {label} ")
        r_l.bold = True
        r_l.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)
        r_d = p.add_run(desc)

    p_flow_title = doc.add_paragraph()
    p_flow_title.paragraph_format.space_before = Pt(6)
    p_flow_title.paragraph_format.space_after = Pt(2)
    r_ft = p_flow_title.add_run("2. Tiến trình tích hợp từ Lab 01 đến Lab 08 thành sản phẩm chính:")
    r_ft.bold = True

    flow_desc = (
        "Dự án được xây dựng theo hình thức nhóm phân tán (Git Flow), mỗi bài Lab giải quyết trọn vẹn một mảng nghiệp vụ: "
        "Khởi tạo kiến trúc và CSDL (Lab 1-2) ➔ Tìm kiếm và chuẩn hóa ngoại lệ (Lab 3) ➔ Vòng đời CRUD công thức và cấu hình Docker (Lab 4) "
        "➔ Bảo mật nâng cao, Token Rotation và phân quyền RBAC (Lab 5) ➔ Xây dựng khung giao diện Frontend Next.js (Lab 6) "
        "➔ Tích hợp chi tiết công thức, dinh dưỡng và xác thực mật khẩu (Lab 7) ➔ Hoàn thiện upload ảnh MinIO, quản trị người dùng, "
        "quản trị danh mục, audit log và chế độ nấu ăn (Lab 8). Toàn bộ các nhánh độc lập của 4 thành viên đã được hợp nhất tuần tự "
        "qua các nhánh integration và cuối cùng được tích hợp thành công vào nhánh main duy nhất trên GitHub."
    )
    p_fd = doc.add_paragraph()
    p_fd.paragraph_format.space_after = Pt(6)
    p_fd.paragraph_format.left_indent = Inches(0.2)
    p_fd.add_run(flow_desc)

    # ========================================================
    # PHẦN II: LIÊN KẾT ĐẾN REPOSITORY CHỨA MÃ NGUỒN
    # ========================================================
    h2 = doc.add_paragraph()
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after = Pt(4)
    rh2 = h2.add_run("II. LIÊN KẾT ĐẾN REPOSITORY CHỨA MÃ NGUỒN & CÁC NHÁNH TÍCH HỢP")
    rh2.bold = True
    rh2.font.size = Pt(13)
    rh2.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    repo_links = [
        ("Kho chứa mã nguồn chính thức (GitHub):", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14"),
        ("Nhánh chính thức hoàn chỉnh của dự án (main):", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14/tree/main"),
        ("Nhánh tích hợp bài Lab 08 (integration-lab8):", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14/tree/integration-lab8"),
        ("Pull Request tích hợp Lab 08 đã Merge vào main (PR #207):", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14/pull/207"),
        ("Pull Request đóng góp Frontend Lab 08 của Bùi Trung Hiếu (PR #206):", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14/pull/206"),
        ("Pull Request tích hợp Lab 07 đã Merge vào main (PR #180):", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14/pull/180"),
        ("Nhánh làm việc của thành viên Nguyễn Nhất Minh:", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14/tree/2312690-Minh"),
        ("Nhánh làm việc của thành viên Bùi Trung Hiếu:", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14/tree/2312611-Hieu"),
        ("Nhánh làm việc của thành viên Phan Thanh Huy:", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14/tree/2312634-Huy"),
        ("Nhánh làm việc của thành viên Nguyễn Thế Khải:", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14/tree/2312640-Khai"),
    ]

    for label, url in repo_links:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2.5)
        p.paragraph_format.left_indent = Inches(0.2)
        r_lbl = p.add_run(f"• {label} ")
        r_lbl.bold = True
        r_url = p.add_run(url)
        r_url.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)
        r_url.underline = True

    # ========================================================
    # PHẦN III: BẢNG PHÂN CÔNG CÔNG VIỆC VÀ KẾT QUẢ THỰC HIỆN
    # ========================================================
    h3 = doc.add_paragraph()
    h3.paragraph_format.space_before = Pt(16)
    h3.paragraph_format.space_after = Pt(4)
    rh3 = h3.add_run("III. TỔNG HỢP CÁC BÀI LAB ĐÃ THỰC HIỆN & BẢNG PHÂN CÔNG CÔNG VIỆC")
    rh3.bold = True
    rh3.font.size = Pt(13)
    rh3.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    p_summary_labs = doc.add_paragraph()
    p_summary_labs.paragraph_format.space_after = Pt(6)
    p_summary_labs.add_run(
        "Dưới đây là bảng tổng hợp các module công việc đã thực hiện từ Lab 01 đến Lab 08 được phân chia cụ thể cho "
        "từng thành viên, chi tiết các bước kỹ thuật đã triển khai và kết quả nghiệm thu trên toàn hệ thống:"
    )

    tasks_table = doc.add_table(rows=1, cols=5)
    tasks_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tasks_table, color="D1D5DB", sz="4")

    # Header
    hdr = tasks_table.rows[0]
    headers_text = ["STT", "Thành viên & Nhóm bài Lab", "Mã công việc & Tên nhiệm vụ cụ thể", "Chi tiết các bước kỹ thuật đã thực hiện", "Kết quả / Tiến độ"]
    widths = [Inches(0.45), Inches(1.8), Inches(1.8), Inches(2.3), Inches(0.65)]
    for idx, text in enumerate(headers_text):
        cell = hdr.cells[idx]
        cell.width = widths[idx]
        set_cell_background(cell, "1E3A8A")
        set_cell_margins(cell, top=80, bottom=80, left=80, right=80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    # Dữ liệu tổng hợp từ Lab 1 đến Lab 8 theo từng thành viên
    all_tasks_data = [
        # 1. NGUYỄN NHẤT MINH
        ("1", "Nguyễn Nhất Minh\n(2312690)\n\nLab 01 - 03:\nKiến trúc Nền tảng &\nTìm kiếm Nâng cao",
         "FR-BKE-001 -> 005\nFR-SEC-001 -> 002\nFR-DOM-001 -> 002",
         "• Dựng Backend Skeleton .NET 10 Clean Architecture 4 tầng.\n• Thiết lập CQRS với MediatR cho Recipe & Category.\n• Mã hóa Refresh Token SHA-256 và cơ chế Token Rotation.\n• Xây dựng Full-Text Search unaccent và Global Exception RFC 7807.",
         "100%\n(Hoàn thành)"),
        ("2", "Nguyễn Nhất Minh\n(2312690)\n\nLab 04 - 05:\nBảo mật Danh tính &\nPhân quyền Chống BOLA",
         "FR-BKE-006 -> 009\nFR-SEC-003 -> 004\nFR-BKE-011 -> 012",
         "• Tích hợp Google OAuth 2.0 và hoàn thiện Auth API cá nhân.\n• Chuẩn hóa JWT Bearer, Fallback Policy và RBAC.\n• Hiện thực Resource-Based Authorization chống BOLA (OWASP API1).\n• Xử lý Token Theft Detection bảo vệ Refresh Token.",
         "100%\n(Hoàn thành)"),
        ("3", "Nguyễn Nhất Minh\n(2312690)\n\nLab 06 - 07:\nClient Interceptor &\nQuên/Đổi Mật khẩu",
         "FR-FTE-027 -> 030\nFR-BKE-014\nFR-FTE-031 -> 033",
         "• Xây dựng Axios Client với Silent Token Refresh Interceptor.\n• Hiện thực API Quên mật khẩu HMAC-SHA256 & Đổi mật khẩu.\n• Xây dựng giao diện /forgot-password và /reset-password có Password Strength Meter và đồng bộ NextAuth.",
         "100%\n(Hoàn thành)"),
        ("4", "Nguyễn Nhất Minh\n(2312690)\n\nLab 08:\nQuản trị Người dùng &\nTác giả Ẩm thực",
         "FR-BKE-016 -> 017\nFR-FTE-044 -> 045",
         "• Xây dựng API Quản lý Người dùng GET /api/v1/users và GET /api/v1/users/authors.\n• API Phân quyền PUT /role và Khóa tài khoản PUT /status kèm tự động thu hồi toàn bộ token.\n• Xây dựng Trang Quản trị Người dùng Admin (/dashboard/users) và Trang Tác giả (/authors).",
         "100%\n(Hoàn thành)"),

        # 2. BÙI TRUNG HIẾU
        ("5", "Bùi Trung Hiếu\n(2312611)\n\nLab 03 - 04:\nForm Recipe Cơ bản &\nDashboard Cá nhân",
         "FR-DOM-007\nFR-FTE-005 -> 006\nFR-FTE-007 -> 010",
         "• Tích hợp giao diện Tìm kiếm & Comment công thức.\n• Xây dựng Dashboard quản lý Profile và danh sách Recipe cá nhân.\n• Xây dựng Form tạo Recipe đa bước kết hợp React Hook Form + Zod.\n• Tích hợp giao diện tải ảnh, nguyên liệu và các bước nấu.",
         "100%\n(Hoàn thành)"),
        ("6", "Bùi Trung Hiếu\n(2312611)\n\nLab 05 - 06:\nKhung Giao diện Next.js &\nshadcn/ui Layout",
         "FR-FTE-011 -> 018",
         "• Khởi tạo Next.js 16 App Router theo Route Groups và TypeScript DTOs.\n• Cài đặt bộ linh kiện shadcn/ui và hệ thống Layout System.\n• Thiết kế giao diện Trang chủ (/) và Trang khám phá công thức (/recipes).\n• Xây dựng giao diện tĩnh Trang chi tiết công thức.",
         "100%\n(Hoàn thành)"),
        ("7", "Bùi Trung Hiếu\n(2312611)\n\nLab 07:\nTrang chủ, Lưới Thẻ &\nHồ sơ Người dùng",
         "FR-FTE-040 -> 043",
         "• Hoàn thiện Trang chủ kết nối dữ liệu công thức mới nhất.\n• Xây dựng Component RecipeCard và RecipeGrid có phân trang linh hoạt.\n• Xây dựng Trang Hồ sơ cá nhân (/profile) và form cập nhật thông tin tác giả (tên, avatar, tiểu sử).",
         "100%\n(Hoàn thành)"),
        ("8", "Bùi Trung Hiếu\n(2312611)\n\nLab 08:\nWizard Công thức, Concurrency\n& Cooking Mode",
         "FR-FTE-049 -> 052",
         "• Trang Thêm mới công thức đa bước (/recipes/new) kiểm tra ràng buộc tối thiểu 1 nguyên liệu + 1 bước.\n• Trang Chỉnh sửa (/recipes/[id]/edit) tích hợp Concurrency Token RowVersion chống xung đột dữ liệu.\n• Vòng đời trạng thái: Draft -> Published -> Archived -> Soft Delete.\n• Chế độ Nấu ăn tập trung toàn màn hình có hẹn giờ & Bộ chỉnh khẩu phần ăn Servings.",
         "100%\n(Hoàn thành)"),

        # 3. PHAN THANH HUY
        ("9", "Phan Thanh Huy\n(2312634)\n\nLab 02 - 04:\nTesting Cơ bản, Logging &\nGiám sát Sức khỏe",
         "FR-TST-001 -> 006\nFR-BKE-010\nFR-DVO-003 -> 004",
         "• Viết bộ Unit Tests cho Domain Entities và Service Layer.\n• Cấu hình Health Checks (/health) giám sát kết nối PostgreSQL & Redis.\n• Tích hợp Serilog Structured Logging ghi log theo Correlation ID.\n• Viết Bogus Data Seeder khởi tạo dữ liệu mẫu phong phú.",
         "100%\n(Hoàn thành)"),
        ("10", "Phan Thanh Huy\n(2312634)\n\nLab 05:\nTài liệu OpenAPI Scalar &\nKiểm thử Phân quyền",
         "FR-DVO-005 -> 006\nFR-TST-007 -> 008",
         "• Tích hợp OpenAPI 3.1 & Scalar UI (/scalar/v1) có Bearer Security Scheme.\n• Bật XML Documentation Comments chuẩn hóa metadata endpoints.\n• Xây dựng bộ kịch bản kiểm thử API tự động culinary-blog.http.\n• Viết Integration Tests kiểm thử ma trận phân quyền TestAuthHandler.",
         "100%\n(Hoàn thành)"),
        ("11", "Phan Thanh Huy\n(2312634)\n\nLab 06 - 07:\nComponent Điều hướng &\nChi tiết Công thức",
         "FR-FTE-019 -> 022\nFR-FTE-037 -> 039\nFR-TST-009",
         "• Xây dựng Header, Footer, Pagination, Skeleton Loading và Toast Feedback.\n• Tích hợp dữ liệu Trang chi tiết công thức (/recipes/[id]).\n• Hiển thị danh sách nguyên liệu, các bước thực hiện và 6 chỉ số dinh dưỡng.\n• Viết kịch bản kiểm thử E2E / Integration cho luồng công thức.",
         "100%\n(Hoàn thành)"),
        ("12", "Phan Thanh Huy\n(2312634)\n\nLab 08:\nAudit Logging Interceptor &\nIntegration Test Suite",
         "FR-DVO-007\nFR-BKE-019\nFR-FTE-048\nFR-TST-010",
         "• Xây dựng AuditLogInterceptor kế thừa SaveChangesInterceptor tự động bắt diff Old/New Values dạng JSONB vào bảng AuditLogs.\n• Xây dựng API GET /api/v1/audit-logs và GET /api/v1/logs có phân trang, lọc.\n• Xây dựng Trang Quản trị Nhật ký (/dashboard/logs) hiển thị JSON diff.\n• Xây dựng bộ 47 bài Integration Tests và 24 bài Unit Tests (71/71 passed).",
         "100%\n(Hoàn thành)"),

        # 4. NGUYỄN THẾ KHẢI
        ("13", "Nguyễn Thế Khải\n(2312640)\n\nLab 01 - 03:\nCơ sở Dữ liệu PostgreSQL,\nSoft Delete & GIN Index",
         "FR-DB-001 -> 006\nFR-INF-001 -> 002\nFR-DOM-003",
         "• Cấu hình Docker Compose cho PostgreSQL 16 và Redis 7.\n• Khởi tạo EF Core Migrations, BaseEntity và ApplicationUser.\n• Xây dựng Soft Delete Interceptor tự động chuyển đổi lệnh xóa thành IsDeleted = true.\n• Cấu hình SearchVector và GIN Index tối ưu Full-Text Search.",
         "100%\n(Hoàn thành)"),
        ("14", "Nguyễn Thế Khải\n(2312640)\n\nLab 04:\nQuản lý Nguyên liệu, Bước nấu &\nMinIO Lưu trữ",
         "FR-DB-007 -> 009\nFR-INF-003",
         "• Hiện thực API Quản lý Nguyên liệu (RecipeIngredient) và Bước nấu (RecipeStep).\n• Tích hợp lưu trữ hình ảnh với MinIO Object Storage tương thích S3.\n• Hiện thực Concurrency Token RowVersion trên thực thể Recipe.",
         "100%\n(Hoàn thành)"),
        ("15", "Nguyễn Thế Khải\n(2312640)\n\nLab 05 - 07:\nRate Limiting, API Versioning &\nLưới Danh mục",
         "FR-INF-004 -> 006\nFR-BKE-013, 015\nFR-FTE-023 -> 026, 034 -> 036",
         "• Thiết lập CORS đa môi trường, Rate Limiting và Security Headers.\n• Cài đặt thư viện Asp.Versioning.Http quản lý API Versioning (/api/v1/).\n• Xây dựng Zustand Stores (auth-store, ui-store, filter-store).\n• Tối ưu API Danh mục có bộ đếm công thức và xây dựng trang lưới /categories.",
         "100%\n(Hoàn thành)"),
        ("16", "Nguyễn Thế Khải\n(2312640)\n\nLab 08:\nHoàn thiện MinIO Storage, Upload\n& Quản trị Danh mục",
         "FR-INF-007\nFR-BKE-018\nFR-FTE-046 -> 047",
         "• Dịch vụ MinioStorageService tương thích S3 API, bucket policy public-read kèm cơ chế Fallback sang Local File Storage.\n• API POST /api/v1/media/upload kiểm tra MIME, dung lượng < 5MB và tính SHA-256 Checksum.\n• Component ImageUploader kéo thả tệp, xem trước ảnh tức thì.\n• Trang Quản trị Danh mục (/dashboard/categories) thêm/sửa/xóa và tải ảnh bìa.",
         "100%\n(Hoàn thành)"),
    ]

    for item in all_tasks_data:
        row = tasks_table.add_row()
        for c_idx, val in enumerate(item):
            cell = row.cells[c_idx]
            cell.width = widths[c_idx]
            set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.size = Pt(9.5)
            if c_idx == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r.bold = True
            elif c_idx == 1:
                r.bold = True
            elif c_idx in [2, 4]:
                if c_idx == 4:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    r.bold = True
                    r.font.color.rgb = RGBColor(0x05, 0x96, 0x69) # Green
                else:
                    r.bold = True

        stt_num = int(item[0])
        bg_color = "FFFFFF" if ((stt_num - 1) // 4) % 2 == 0 else "F8FAFC"
        for c in row.cells:
            set_cell_background(c, bg_color)

    # Đánh giá tổng kết
    p_eval = doc.add_paragraph()
    p_eval.paragraph_format.space_before = Pt(8)
    p_eval.paragraph_format.space_after = Pt(4)
    r_ev1 = p_eval.add_run("Kết luận đánh giá tiến độ:\n")
    r_ev1.bold = True
    r_ev1.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    p_eval.add_run(
        "• Toàn bộ 16 nhóm công việc lớn bao quát từ Lab 01 đến Lab 08 đã được 4 thành viên hoàn thành 100% khối lượng.\n"
        "• Tình trạng các chức năng: Hoàn thành đầy đủ, không có chức năng nào bị bỏ dở hoặc chưa hoàn thành.\n"
        "• Độ ổn định hệ thống: Biên dịch thành công 100% trên cả Backend .NET và Frontend Next.js; vượt qua toàn bộ 71 bài kiểm thử tự động (24 Unit Tests + 47 Integration Tests)."
    )

    # ========================================================
    # PHẦN IV: HÌNH ẢNH MINH HỌA DEMO SẢN PHẨM HOÀN CHỈNH
    # ========================================================
    h4 = doc.add_paragraph()
    h4.paragraph_format.space_before = Pt(16)
    h4.paragraph_format.space_after = Pt(4)
    rh4 = h4.add_run("IV. HÌNH ẢNH CHỤP MINH HỌA DEMO SẢN PHẨM HOÀN CHỈNH")
    rh4.bold = True
    rh4.font.size = Pt(13)
    rh4.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    p_demo_intro = doc.add_paragraph()
    p_demo_intro.paragraph_format.space_after = Pt(8)
    r_di = p_demo_intro.add_run(
        "Dưới đây là các hình ảnh chụp thực tế từ hệ thống Culinary Blog đang hoạt động, minh chứng cho các tính năng "
        "đã hoàn thiện và tích hợp vào chương trình chính trên nhánh main:"
    )
    r_di.italic = True
    r_di.font.size = Pt(10)

    demo_screenshots = [
        ("01_login_page.png", "Hình 1: Màn hình Đăng nhập tích hợp tiện ích Demo 1-Click đa vai trò (Admin, Author, User)"),
        ("04_admin_user_management.png", "Hình 2: Trang Quản trị Người dùng dành cho Admin (/dashboard/users) - Phân quyền vai trò và Khóa tài khoản"),
        ("07_authors_list.png", "Hình 3: Trang Danh sách Đầu bếp & Tác giả công khai (/authors) hiển thị tiểu sử và số lượng công thức đóng góp"),
        ("05_admin_category_management.png", "Hình 4: Trang Quản trị Danh mục Công thức cho Admin (/dashboard/categories) tích hợp tải ảnh bìa danh mục"),
        ("06_admin_audit_logs.png", "Hình 5: Trang Quản trị Nhật ký Hệ thống (/dashboard/logs) hiển thị chi tiết Audit Log Diff (JSONB)"),
        ("03_create_recipe_wizard.png", "Hình 6: Trang Thêm mới Công thức đa bước (/recipes/new) tích hợp tải ảnh MinIO và nhập 6 chỉ số dinh dưỡng"),
        ("02_recipes_catalog.png", "Hình 7: Trang Danh mục & Khám phá Công thức (/recipes) có bộ lọc danh mục và sắp xếp đa tiêu chí"),
        ("01_home_page.png", "Hình 8: Trang chủ Hệ thống Culinary Blog (/) với giao diện responsive hiện đại và bài viết nổi bật"),
        ("09_forgot_password.png", "Hình 9: Trang Quên mật khẩu (/forgot-password) có cơ chế chống dò quét tài khoản và đo độ mạnh mật khẩu"),
        ("10_scalar_api_docs.png", "Hình 10: Tài liệu API tương tác chuẩn OpenAPI 3.1 & Scalar UI tại đường dẫn /scalar/v1"),
        ("11_test_suite_passed.png", "Hình 11: Kết quả kiểm thử tự động toàn diện - 100% vượt qua (24 Unit Tests + 47 Integration Tests)"),
    ]

    sc_dir = r"D:\PTUDWEBNC_Nhom14\docs\screenshots"
    for img_name, caption in demo_screenshots:
        img_path = os.path.join(sc_dir, img_name)
        if os.path.exists(img_path):
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(8)
            p_img.paragraph_format.space_after = Pt(2)
            run_img = p_img.add_run()
            run_img.add_picture(img_path, width=Inches(6.0))

            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_after = Pt(10)
            run_cap = p_cap.add_run(caption)
            run_cap.italic = True
            run_cap.font.size = Pt(9.5)
            run_cap.font.color.rgb = RGBColor(0x4B, 0x55, 0x63)

    # ========================================================
    # PHẦN V: HƯỚNG DẪN CÀI ĐẶT VÀ KHỞI CHẠY CHƯƠNG TRÌNH
    # ========================================================
    h5 = doc.add_paragraph()
    h5.paragraph_format.space_before = Pt(16)
    h5.paragraph_format.space_after = Pt(4)
    rh5 = h5.add_run("V. HƯỚNG DẪN CÀI ĐẶT VÀ KHỞI CHẠY CHƯƠNG TRÌNH (TỪ A ĐẾN Z)")
    rh5.bold = True
    rh5.font.size = Pt(13)
    rh5.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    p_p5 = doc.add_paragraph()
    p_p5.paragraph_format.space_after = Pt(4)
    r_p5_1 = p_p5.add_run("1. Yêu cầu môi trường cài đặt (Prerequisites):\n")
    r_p5_1.bold = True
    p_p5.add_run("• Hệ điều hành: Windows 10/11, macOS hoặc Linux.\n")
    p_p5.add_run("• Docker Desktop: Đang chạy (để vận hành cụm PostgreSQL 16, Redis 7, MinIO Object Storage).\n")
    p_p5.add_run("• .NET SDK: Phiên bản 10.0 (tương thích tối thiểu .NET 9.0).\n")
    p_p5.add_run("• Node.js: Phiên bản LTS v20.x trở lên (khuyên dùng Node v22+) & npm.\n")
    p_p5.add_run("• Git Client.")

    p_steps_title = doc.add_paragraph()
    p_steps_title.paragraph_format.space_before = Pt(4)
    p_steps_title.paragraph_format.space_after = Pt(2)
    r_st = p_steps_title.add_run("2. Các bước cài đặt và khởi chạy chi tiết:")
    r_st.bold = True

    guide_steps = [
        ("Bước 1: Tải mã nguồn từ GitHub nhánh main chính thức",
         "Mở terminal và thực hiện clone dự án:\n"
         "git clone https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14.git\n"
         "cd PTUDWEBNC_Nhom14\n"
         "git checkout main\n"
         "git pull origin main"),
        ("Bước 2: Khởi động cơ sở dữ liệu và hạ tầng phụ trợ (Docker Compose)",
         "Mở Docker Desktop, sau đó chạy lệnh khởi động cơ sở dữ liệu và lưu trữ:\n"
         "docker compose -f culinary-blog/docker-compose.yml up -d\n"
         "-> CSDL PostgreSQL 16: Cổng 5432 (User: postgres, Password: postgres, Database: CulinaryBlogDb)\n"
         "-> Bộ nhớ đệm Redis 7: Cổng 6379\n"
         "-> Lưu trữ đối tượng MinIO S3: Cổng 9000 (API) và 9001 (Console UI: admin / password123)"),
        ("Bước 3: Khởi động Backend Web API (.NET 10 Minimal APIs)",
         "Chạy lệnh khởi động máy chủ API (chương trình sẽ tự động thực hiện Migration CSDL và nạp dữ liệu mẫu Bogus Seeder):\n"
         "dotnet run --project culinary-blog/src/backend/src/CulinaryBlog.API/CulinaryBlog.API.csproj --launch-profile http\n"
         "-> Địa chỉ API: http://localhost:5075\n"
         "-> Kiểm tra sức khỏe hệ thống: http://localhost:5075/health (Healthy)\n"
         "-> Tài liệu tương tác API (Scalar UI): http://localhost:5075/scalar/v1"),
        ("Bước 4: Khởi động giao diện người dùng Frontend (Next.js 16 App Router)",
         "Mở một cửa sổ Terminal mới và thực hiện lệnh cài đặt gói và chạy dev server:\n"
         "cd culinary-blog/src/frontend\n"
         "npm install\n"
         "npm run dev\n"
         "-> Địa chỉ Website ứng dụng: http://localhost:3000"),
        ("Bước 5: Đăng nhập trải nghiệm với các tài khoản mẫu Demo 1-Click",
         "Truy cập vào http://localhost:3000/login, sử dụng tính năng Demo 1-Click hoặc nhập thông tin mẫu:\n"
         "• Quản trị viên (Admin): admin@culinary.com | Mật khẩu: Password123! (Quyền quản trị Users, Categories, Logs)\n"
         "• Đầu bếp (Author): chef.hieu@culinary.com | Mật khẩu: Password123! (Quyền tạo/sửa công thức, upload ảnh)\n"
         "• Thành viên (User): member.huy@culinary.com | Mật khẩu: Password123! (Xem công thức, yêu thích, bộ sưu tập)"),
    ]

    for title, content in guide_steps:
        p_s = doc.add_paragraph()
        p_s.paragraph_format.space_before = Pt(4)
        p_s.paragraph_format.space_after = Pt(2)
        p_s.paragraph_format.left_indent = Inches(0.2)
        r_t = p_s.add_run(f"• {title}:\n")
        r_t.bold = True
        r_t.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

        p_c = doc.add_paragraph()
        p_c.paragraph_format.space_after = Pt(4)
        p_c.paragraph_format.left_indent = Inches(0.4)
        r_c = p_c.add_run(content)
        r_c.font.size = Pt(10)
        r_c.font.color.rgb = RGBColor(0x37, 0x41, 0x51)

    p_run_tests = doc.add_paragraph()
    p_run_tests.paragraph_format.space_before = Pt(6)
    p_run_tests.paragraph_format.space_after = Pt(2)
    r_rt = p_run_tests.add_run("3. Lệnh chạy bộ kiểm thử tự động toàn diện:")
    r_rt.bold = True

    p_cmd_test = doc.add_paragraph()
    p_cmd_test.paragraph_format.left_indent = Inches(0.2)
    p_cmd_test.paragraph_format.space_after = Pt(2)
    p_cmd_test.add_run("• Chạy 24 bài Unit Tests Backend:\n")
    p_cmd_test.add_run("dotnet test culinary-blog/src/backend/tests/CulinaryBlog.UnitTests/CulinaryBlog.UnitTests.csproj\n-> Kết quả: Passed! 24/24 tests passed (100%).\n\n")

    p_cmd_test.add_run("• Chạy 47 bài Integration Tests Backend (kết nối PostgreSQL thật):\n")
    p_cmd_test.add_run("$env:ConnectionStrings__DefaultConnection=\"Host=localhost;Port=5432;Database=culinaryblog_test;Username=postgres;Password=postgres\"\n")
    p_cmd_test.add_run("dotnet test culinary-blog/src/backend/tests/CulinaryBlog.IntegrationTests/CulinaryBlog.IntegrationTests.csproj\n-> Kết quả: Passed! 47/47 tests passed (100%).\n")
    p_cmd_test.add_run("-> Tổng kết: 71/71 bài kiểm thử tự động đạt 100%.")

    # Lưu file Word tổng hợp
    out_docx_repo = r"D:\PTUDWEBNC_Nhom14\BaoCao_TongKet_DuAn_Lab01_Lab08_Nhom14.docx"
    out_docx_artifact = r"C:\Users\admin\.gemini\antigravity\brain\9b9cdd9e-8704-4d25-b492-42f59b703114\BaoCao_TongKet_DuAn_Lab01_Lab08_Nhom14.docx"
    doc.save(out_docx_repo)
    doc.save(out_docx_artifact)
    print(f"Master Report generated successfully:\n1. {out_docx_repo}\n2. {out_docx_artifact}")

if __name__ == "__main__":
    build_master_report()
