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

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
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

def build_report():
    doc = docx.Document()

    # Thiết lập lề trang chuẩn 2.0 cm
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

    # 1. TIÊU NGỮ VÀ TIÊU ĐỀ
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
    p_div.paragraph_format.space_after = Pt(12)
    r_div = p_div.add_run("❖  ❖  ❖")
    r_div.font.size = Pt(9)
    r_div.font.color.rgb = RGBColor(0x9C, 0xA3, 0xAF)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(4)
    r_t1 = p_title.add_run("BÁO CÁO BÀI TẬP LAB 08 (NHÓM 14)\n")
    r_t1.bold = True
    r_t1.font.size = Pt(16)
    r_t1.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A) # Deep Navy

    r_t2 = p_title.add_run("MÔN: PHÁT TRIỂN ỨNG DỤNG WEB NÂNG CAO\n")
    r_t2.bold = True
    r_t2.font.size = Pt(13)
    r_t2.font.color.rgb = RGBColor(0x11, 0x18, 0x27)

    r_t3 = p_title.add_run("Đề tài: Nền tảng Chia sẻ & Khám phá Công thức Ẩm thực (Culinary Blog)")
    r_t3.italic = True
    r_t3.font.size = Pt(12)
    r_t3.font.color.rgb = RGBColor(0x4B, 0x55, 0x63)

    # Bảng thông tin nhóm
    info_table = doc.add_table(rows=5, cols=4)
    info_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(info_table, color="E5E7EB", sz="4")

    headers_info = [
        ("STT", "Họ và tên", "MSSV", "Vai trò đảm nhiệm"),
        ("1", "Nguyễn Nhất Minh", "2312690", "Trưởng nhóm, Backend Architecture & Security"),
        ("2", "Bùi Trung Hiếu", "2312611", "Frontend Lead, Recipe Wizard & Cooking Mode"),
        ("3", "Phan Thanh Huy", "2312634", "DevOps, Audit Logging & Integration Testing"),
        ("4", "Nguyễn Thế Khải", "2312640", "Database & Infrastructure, MinIO & Category Admin"),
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

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(8)
    p_spacer.paragraph_format.space_after = Pt(2)

    # ========================================================
    # PHẦN I: THÔNG TIN LIÊN KẾT MÃ NGUỒN (REPOSITORY & BRANCHES)
    # ========================================================
    h1 = doc.add_paragraph()
    h1.paragraph_format.space_before = Pt(14)
    h1.paragraph_format.space_after = Pt(4)
    rh1 = h1.add_run("I. LIÊN KẾT ĐẾN REPOSITORY CHỨA MÃ NGUỒN")
    rh1.bold = True
    rh1.font.size = Pt(13)
    rh1.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    repo_data = [
        ("Kho chứa mã nguồn chính (GitHub):", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14"),
        ("Nhánh chính thức hoàn chỉnh (main):", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14/tree/main"),
        ("Nhánh tích hợp bài Lab 08 (integration-lab8):", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14/tree/integration-lab8"),
        ("Pull Request tích hợp Lab 08 (PR #207 - Merged):", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14/pull/207"),
        ("Nhánh làm việc thành viên Nguyễn Nhất Minh:", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14/tree/2312690-Minh"),
        ("Nhánh làm việc thành viên Bùi Trung Hiếu:", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14/tree/2312611-Hieu (PR #206)"),
        ("Nhánh làm việc thành viên Phan Thanh Huy:", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14/tree/2312634-Huy"),
        ("Nhánh làm việc thành viên Nguyễn Thế Khải:", "https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14/tree/2312640-Khai"),
    ]

    for label, url in repo_data:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.left_indent = Inches(0.2)
        r_lbl = p.add_run(f"• {label} ")
        r_lbl.bold = True
        r_url = p.add_run(url)
        r_url.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)
        r_url.underline = True

    # ========================================================
    # PHẦN II: BẢNG PHÂN CÔNG CÔNG VIỆC VÀ KẾT QUẢ THỰC HIỆN
    # ========================================================
    h2 = doc.add_paragraph()
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after = Pt(4)
    rh2 = h2.add_run("II. BẢNG PHÂN CÔNG CÔNG VIỆC VÀ KẾT QUẢ THỰC HIỆN (LAB 08)")
    rh2.bold = True
    rh2.font.size = Pt(13)
    rh2.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    p_note = doc.add_paragraph()
    p_note.paragraph_format.space_after = Pt(6)
    r_note = p_note.add_run("Ghi chú đánh giá: Toàn bộ 16/16 nhiệm vụ được phân công cho 4 thành viên trong Lab 08 đã được hoàn thiện 100%, tích hợp sạch sẽ vào nhánh main qua Pull Request #207, biên dịch thành công không phát sinh lỗi và vượt qua 71 bài kiểm thử tự động.")
    r_note.italic = True
    r_note.font.size = Pt(10)
    r_note.font.color.rgb = RGBColor(0x4B, 0x55, 0x63)

    tasks_table = doc.add_table(rows=1, cols=5)
    tasks_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tasks_table, color="D1D5DB", sz="4")

    # Header
    hdr = tasks_table.rows[0]
    headers_text = ["STT", "Thành viên & Nhiệm vụ", "Chi tiết công việc đã thực hiện & Tình trạng", "Liên kết GitHub", "Kết quả / Tiến độ"]
    widths = [Inches(0.45), Inches(1.8), Inches(3.1), Inches(1.0), Inches(0.65)]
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

    # Dữ liệu 16 công việc
    tasks_data = [
        # 1. Nguyễn Nhất Minh
        ("1", "Nguyễn Nhất Minh\n(2312690)\n\nFR-BKE-016:\nAPI Quản lý Người dùng & Tác giả",
         "Đã hoàn thành:\n- Xây dựng API GET /api/v1/users (phân trang, tìm kiếm, lọc theo vai trò) và GET /api/v1/users/{id}.\n- Xây dựng API GET /api/v1/users/authors trả về danh sách đầu bếp công khai kèm số lượng công thức.\n- Chuẩn hóa DTO UserManagementDto, phân quyền Admin chặt chẽ.\nChưa hoàn thành: Không có.",
         "Branch:\n2312690-Minh", "100%\n(Hoàn thành)"),
        ("2", "Nguyễn Nhất Minh\n(2312690)\n\nFR-BKE-017:\nAPI Phân quyền & Khóa tài khoản",
         "Đã hoàn thành:\n- Hiện thực lệnh MediatR PUT /api/v1/users/{id}/role cập nhật vai trò Admin/Author/User.\n- Hiện thực API PUT /api/v1/users/{id}/status bật/tắt kích hoạt tài khoản.\n- Tự động xoay SecurityStamp và thu hồi (revoke) toàn bộ Refresh Token khi khóa tài khoản để vô hiệu hóa phiên ngay tức thì.\nChưa hoàn thành: Không có.",
         "Branch:\n2312690-Minh", "100%\n(Hoàn thành)"),
        ("3", "Nguyễn Nhất Minh\n(2312690)\n\nFR-FTE-044:\nTrang Quản trị Người dùng cho Admin",
         "Đã hoàn thành:\n- Xây dựng giao diện bảng dữ liệu người dùng tại /dashboard/users theo chuẩn Tailwind.\n- Bộ lọc theo vai trò và thanh tìm kiếm tên, email tức thời.\n- Modal phân quyền tài khoản và modal xác nhận khóa tài khoản có nhập lý do chi tiết.\nChưa hoàn thành: Không có.",
         "Branch:\n2312690-Minh", "100%\n(Hoàn thành)"),
        ("4", "Nguyễn Nhất Minh\n(2312690)\n\nFR-FTE-045:\nTrang Danh sách Tác giả ẩm thực",
         "Đã hoàn thành:\n- Thiết kế trang công khai /authors hiển thị danh sách thẻ đầu bếp/tác giả trực quan.\n- Hiển thị avatar, tên, tiểu sử, huy hiệu chuyên môn và số lượng công thức đóng góp.\n- Hỗ trợ phân trang và liên kết lọc công thức theo từng tác giả.\nChưa hoàn thành: Không có.",
         "Branch:\n2312690-Minh", "100%\n(Hoàn thành)"),

        # 2. Nguyễn Thế Khải
        ("5", "Nguyễn Thế Khải\n(2312640)\n\nFR-INF-007:\nDịch vụ MinIO Object Storage",
         "Đã hoàn thành:\n- Xây dựng MinioStorageService tương thích hoàn toàn chuẩn AWS S3 API.\n- Cấu hình tự động khởi tạo bucket 'culinary-blog' với bucket policy public-read.\n- Thiết kế cơ chế Fallback thông minh: tự động chuyển sang Local File Storage (wwwroot/uploads) khi mất kết nối MinIO.\nChưa hoàn thành: Không có.",
         "Branch:\n2312640-Khai", "100%\n(Hoàn thành)"),
        ("6", "Nguyễn Thế Khải\n(2312640)\n\nFR-BKE-018:\nAPI Upload hình ảnh đa phương tiện",
         "Đã hoàn thành:\n- Xây dựng endpoint POST /api/v1/media/upload kiểm tra định dạng (JPEG, PNG, WebP) và dung lượng (< 5MB).\n- Sinh mã băm SHA-256 Checksum chống tải tệp trùng lặp.\n- Lưu thông tin hình ảnh vào bảng RecipeImages liên kết với công thức.\nChưa hoàn thành: Không có.",
         "Branch:\n2312640-Khai", "100%\n(Hoàn thành)"),
        ("7", "Nguyễn Thế Khải\n(2312640)\n\nFR-FTE-046:\nComponent ImageUploader",
         "Đã hoàn thành:\n- Xây dựng linh kiện ImageUploader.tsx hỗ trợ kéo thả tệp (Drag-and-Drop) trực quan.\n- Xem trước ảnh tức thì (Preview) và kiểm tra kích thước/định dạng tệp trước khi gửi.\n- Thanh tiến trình tải lên và tùy chọn gán làm ảnh đại diện chính (Primary Image).\nChưa hoàn thành: Không có.",
         "Branch:\n2312640-Khai", "100%\n(Hoàn thành)"),
        ("8", "Nguyễn Thế Khải\n(2312640)\n\nFR-FTE-047:\nTrang Quản trị Danh mục cho Admin",
         "Đã hoàn thành:\n- Xây dựng giao diện /dashboard/categories hiển thị danh sách danh mục có đếm số công thức.\n- Form tạo mới và chỉnh sửa danh mục có tích hợp tải ảnh bìa danh mục thực tế.\n- Thao tác xóa danh mục có hộp thoại xác nhận an toàn.\nChưa hoàn thành: Không có.",
         "Branch:\n2312640-Khai", "100%\n(Hoàn thành)"),

        # 3. Phan Thanh Huy
        ("9", "Phan Thanh Huy\n(2312634)\n\nFR-DVO-007:\nHệ thống Audit Log EF Core Interceptor",
         "Đã hoàn thành:\n- Hiện thực AuditLogInterceptor.cs kế thừa SaveChangesInterceptor của EF Core.\n- Tự động theo dõi các EntityEntry (Added, Modified, SoftDelete) và phân tích diff (OldValues vs NewValues) dạng JSONB.\n- Tự động ghi UserId, Action, EntityName, Timestamp vào bảng AuditLogs.\nChưa hoàn thành: Không có.",
         "Branch:\n2312634-Huy", "100%\n(Hoàn thành)"),
        ("10", "Phan Thanh Huy\n(2312634)\n\nFR-BKE-019:\nAPI Truy vấn Nhật ký Hệ thống",
         "Đã hoàn thành:\n- Xây dựng API GET /api/v1/audit-logs và GET /api/v1/logs truy vấn nhật ký kiểm toán.\n- Hỗ trợ lọc theo thực thể, hành động, khoảng ngày và phân trang giảm dần theo thời gian.\n- Phân quyền AdminOnly bảo vệ an toàn nhật ký hệ thống.\nChưa hoàn thành: Không có.",
         "Branch:\n2312634-Huy", "100%\n(Hoàn thành)"),
        ("11", "Phan Thanh Huy\n(2312634)\n\nFR-FTE-048:\nTrang Quản trị Nhật ký Hệ thống",
         "Đã hoàn thành:\n- Xây dựng giao diện /dashboard/logs hiển thị dòng thời gian thao tác (Audit Timeline).\n- Nhãn màu trực quan phân loại hành động (Thêm: Xanh, Sửa: Vàng, Xóa: Đỏ).\n- Modal xem chi tiết thay đổi dữ liệu (JSON Diff View) với định dạng dễ đọc.\nChưa hoàn thành: Không có.",
         "Branch:\n2312634-Huy", "100%\n(Hoàn thành)"),
        ("12", "Phan Thanh Huy\n(2312634)\n\nFR-TST-010:\nKiểm thử tích hợp (Integration Tests)",
         "Đã hoàn thành:\n- Xây dựng bộ kiểm thử tích hợp chuyên sâu trong AuditLogIntegrationTests.cs (47 tests) và Unit Tests (24 tests).\n- Kiểm tra toàn diện việc ghi nhận audit logs, bảo mật phân quyền, tải ảnh MinIO và vòng đời công thức.\n- 100% kiểm thử chạy vượt qua thành công (71/71 tests passed).\nChưa hoàn thành: Không có.",
         "Branch:\n2312634-Huy", "100%\n(Hoàn thành)"),

        # 4. Bùi Trung Hiếu
        ("13", "Bùi Trung Hiếu\n(2312611)\n\nFR-FTE-049:\nTrang Thêm mới Công thức đa bước",
         "Đã hoàn thành:\n- Xây dựng Form Wizard 4 bước (/recipes/new): Thông tin cơ bản -> Nguyên liệu -> Các bước thực hiện -> Dinh dưỡng & Đăng tải.\n- Tích hợp linh kiện ImageUploader tải ảnh đại diện và ảnh các bước thực hiện.\n- Kiểm tra ràng buộc nghiệp vụ: tối thiểu 1 nguyên liệu và 1 bước thực hiện trước khi cho phép xuất bản.\nChưa hoàn thành: Không có.",
         "Branch:\n2312611-Hieu\n(PR #206)", "100%\n(Hoàn thành)"),
        ("14", "Bùi Trung Hiếu\n(2312611)\n\nFR-FTE-050:\nTrang Chỉnh sửa Công thức & RowVersion",
         "Đã hoàn thành:\n- Xây dựng trang /recipes/[id]/edit cho phép tác giả cập nhật toàn bộ thông tin công thức.\n- Gửi kèm Concurrency Token RowVersion trong header If-Match khi cập nhật.\n- Bắt lỗi HTTP 409 Concurrency Conflict, hiển thị cảnh báo đỏ và nút Tải lại dữ liệu mới nhất (Reload).\nChưa hoàn thành: Không có.",
         "Branch:\n2312611-Hieu\n(PR #206)", "100%\n(Hoàn thành)"),
        ("15", "Bùi Trung Hiếu\n(2312611)\n\nFR-FTE-051:\nLuồng Chuyển đổi Trạng thái Công thức",
         "Đã hoàn thành:\n- Quản lý trọn vẹn vòng đời: Draft -> Published -> Archived -> Deleted (xóa mềm).\n- Đồng bộ nhãn trạng thái và nút thao tác trên RecipeCard, trang chi tiết và trang edit.\n- Xử lý xác nhận nhanh khi tác giả muốn lưu trữ hoặc xuất bản công thức.\nChưa hoàn thành: Không có.",
         "Branch:\n2312611-Hieu\n(PR #206)", "100%\n(Hoàn thành)"),
        ("16", "Bùi Trung Hiếu\n(2312611)\n\nFR-FTE-052:\nChế độ Nấu ăn & Điều chỉnh Khẩu phần",
         "Đã hoàn thành:\n- Chế độ Nấu ăn tập trung (CookingModeModal.tsx) toàn màn hình, chữ lớn, bộ hẹn giờ đếm ngược có chuông báo Web Audio, khay xem nguyên liệu và giữ sáng màn hình với Screen Wake Lock API.\n- Khẩu phần (Servings Scaler): Tự động nhân tỷ lệ định lượng nguyên liệu theo số người ăn, có nút đặt lại về ban đầu.\nChưa hoàn thành: Không có.",
         "Branch:\n2312611-Hieu\n(PR #206)", "100%\n(Hoàn thành)"),
    ]

    for item in tasks_data:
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
            elif c_idx in [3, 4]:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                if c_idx == 4:
                    r.bold = True
                    r.font.color.rgb = RGBColor(0x05, 0x96, 0x69) # Green

        # Phân màu nền nhẹ cho từng thành viên
        stt_num = int(item[0])
        bg_color = "FFFFFF" if ((stt_num - 1) // 4) % 2 == 0 else "F8FAFC"
        for c in row.cells:
            set_cell_background(c, bg_color)

    # ========================================================
    # PHẦN III: HÌNH ẢNH DEMO SẢN PHẨM (CHỤP TRỰC TIẾP TỪ HỆ THỐNG)
    # ========================================================
    h3 = doc.add_paragraph()
    h3.paragraph_format.space_before = Pt(16)
    h3.paragraph_format.space_after = Pt(4)
    rh3 = h3.add_run("III. HÌNH ẢNH CHỤP MINH HỌA DEMO SẢN PHẨM")
    rh3.bold = True
    rh3.font.size = Pt(13)
    rh3.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    p_demo_desc = doc.add_paragraph()
    p_demo_desc.paragraph_format.space_after = Pt(8)
    r_demo = p_demo_desc.add_run("Dưới đây là hình ảnh chụp thực tế các chức năng cốt lõi đã hoàn thiện trên môi trường chạy thử nghiệm của hệ thống Culinary Blog:")
    r_demo.italic = True
    r_demo.font.size = Pt(10)

    screenshots_info = [
        ("01_login_page.png", "Hình 1: Màn hình Đăng nhập tích hợp tiện ích Demo 1-Click đa vai trò (Admin, Author, User)"),
        ("04_admin_user_management.png", "Hình 2: Trang Quản trị Người dùng cho Admin (/dashboard/users) - Phân quyền vai trò và Khóa tài khoản"),
        ("07_authors_list.png", "Hình 3: Trang Danh sách Đầu bếp & Tác giả công khai (/authors) hiển thị tiểu sử và số lượng công thức"),
        ("05_admin_category_management.png", "Hình 4: Trang Quản trị Danh mục Công thức cho Admin (/dashboard/categories) tích hợp tải ảnh bìa"),
        ("06_admin_audit_logs.png", "Hình 5: Trang Quản trị Nhật ký Hệ thống (/dashboard/logs) hiển thị Audit Log Diff chi tiết"),
        ("03_create_recipe_wizard.png", "Hình 6: Trang Thêm mới Công thức đa bước (/recipes/new) tích hợp tải ảnh MinIO và chỉ số dinh dưỡng"),
        ("02_recipes_catalog.png", "Hình 7: Trang Danh mục & Khám phá Công thức (/recipes) có bộ lọc danh mục và sắp xếp đa tiêu chí"),
        ("01_home_page.png", "Hình 8: Trang chủ Hệ thống Culinary Blog (/) với bố cục hiện đại, hiển thị công thức mới và đầu bếp nổi bật"),
        ("09_forgot_password.png", "Hình 9: Trang Quên mật khẩu (/forgot-password) và Đặt lại mật khẩu có Password Strength Meter"),
        ("10_scalar_api_docs.png", "Hình 10: Tài liệu API tương tác chuẩn OpenAPI 3.1 & Scalar UI tại đường dẫn /scalar/v1"),
    ]

    sc_dir = r"D:\PTUDWEBNC_Nhom14\docs\screenshots"
    for img_name, caption in screenshots_info:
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
    # PHẦN IV: HƯỚNG DẪN CÀI ĐẶT VÀ CHẠY CHƯƠNG TRÌNH
    # ========================================================
    h4 = doc.add_paragraph()
    h4.paragraph_format.space_before = Pt(16)
    h4.paragraph_format.space_after = Pt(4)
    rh4 = h4.add_run("IV. HƯỚNG DẪN CÀI ĐẶT VÀ CHẠY CHƯƠNG TRÌNH (SETUP GUIDE)")
    rh4.bold = True
    rh4.font.size = Pt(13)
    rh4.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    p_pre = doc.add_paragraph()
    p_pre.paragraph_format.space_after = Pt(4)
    r_pre_t = p_pre.add_run("1. Yêu cầu môi trường tiên quyết (Prerequisites):\n")
    r_pre_t.bold = True
    p_pre.add_run("• Hệ điều hành: Windows 10/11, macOS hoặc Linux.\n")
    p_pre.add_run("• Docker Desktop: Đang chạy (để khởi tạo PostgreSQL 16, Redis 7, MinIO).\n")
    p_pre.add_run("• .NET SDK: Phiên bản 10.0 (hoặc tối thiểu .NET 9.0).\n")
    p_pre.add_run("• Node.js: Phiên bản LTS v20.x trở lên (khuyên dùng Node v22+) & npm.\n")
    p_pre.add_run("• Git Client.")

    p_steps = doc.add_paragraph()
    p_steps.paragraph_format.space_before = Pt(4)
    p_steps.paragraph_format.space_after = Pt(2)
    r_st = p_steps.add_run("2. Các bước cài đặt và khởi chạy dự án:")
    r_st.bold = True

    steps = [
        ("Bước 1: Tải mã nguồn từ GitHub nhánh main",
         "Mở terminal và clone mã nguồn chính thức về máy:\n"
         "git clone https://github.com/Nguyen-Minh123/PTUDWEBNC_Nhom14.git\n"
         "cd PTUDWEBNC_Nhom14\n"
         "git checkout main\n"
         "git pull origin main"),
        ("Bước 2: Khởi động cơ sở hạ tầng (PostgreSQL, Redis, MinIO)",
         "Mở Docker Desktop, sau đó thực hiện lệnh khởi chạy toàn bộ dịch vụ phụ trợ:\n"
         "docker compose -f culinary-blog/docker-compose.yml up -d\n"
         "-> Cổng CSDL PostgreSQL: 5432 (User: postgres, Password: postgres, Database: CulinaryBlogDb)\n"
         "-> Cổng Redis Cache: 6379\n"
         "-> Cổng MinIO S3: 9000 (API) và 9001 (Console UI: admin / password123)"),
        ("Bước 3: Khởi động máy chủ Backend Web API (.NET 10)",
         "Chạy lệnh khởi động Backend API (hệ thống sẽ tự động thực hiện Migration và Seed dữ liệu mẫu):\n"
         "dotnet run --project culinary-blog/src/backend/src/CulinaryBlog.API/CulinaryBlog.API.csproj --launch-profile http\n"
         "-> Địa chỉ API: http://localhost:5075\n"
         "-> Kiểm tra sức khỏe hệ thống: http://localhost:5075/health (Healthy)\n"
         "-> Tài liệu tương tác API (Scalar UI): http://localhost:5075/scalar/v1"),
        ("Bước 4: Khởi động ứng dụng giao diện Frontend (Next.js 16)",
         "Mở một cửa sổ Terminal mới và chạy các lệnh:\n"
         "cd culinary-blog/src/frontend\n"
         "npm install\n"
         "npm run dev\n"
         "-> Địa chỉ Website ứng dụng: http://localhost:3000"),
        ("Bước 5: Đăng nhập trải nghiệm với các tài khoản mẫu (Demo 1-Click)",
         "Truy cập vào http://localhost:3000/login, sử dụng các tài khoản mẫu đã được cấu hình sẵn:\n"
         "• Quản trị viên (Admin): admin@culinary.com | Mật khẩu: Password123! (Toàn quyền quản trị Users, Danh mục, Audit Logs)\n"
         "• Đầu bếp (Author): chef.hieu@culinary.com | Mật khẩu: Password123! (Quyền tạo/sửa công thức, upload ảnh)\n"
         "• Thành viên (User): member.huy@culinary.com | Mật khẩu: Password123! (Xem công thức, yêu thích, bộ sưu tập)"),
    ]

    for title, content in steps:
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

    # Lệnh chạy kiểm thử tự động
    p_test_title = doc.add_paragraph()
    p_test_title.paragraph_format.space_before = Pt(6)
    p_test_title.paragraph_format.space_after = Pt(2)
    r_tt = p_test_title.add_run("3. Lệnh chạy bộ kiểm thử tự động (Unit Tests & Integration Tests):")
    r_tt.bold = True

    p_tcmd = doc.add_paragraph()
    p_tcmd.paragraph_format.left_indent = Inches(0.2)
    p_tcmd.paragraph_format.space_after = Pt(2)
    r_tcmd = p_tcmd.add_run("• Chạy 24 bài Unit Tests Backend:\n")
    r_tcmd.bold = True
    p_tcmd.add_run("dotnet test culinary-blog/src/backend/tests/CulinaryBlog.UnitTests/CulinaryBlog.UnitTests.csproj\n-> Kết quả: Passed! 24/24 tests passed (100%).\n\n")
    
    r_icmd = p_tcmd.add_run("• Chạy 47 bài Integration Tests Backend (yêu cầu PostgreSQL test database):\n")
    r_icmd.bold = True
    p_tcmd.add_run("$env:ConnectionStrings__DefaultConnection=\"Host=localhost;Port=5432;Database=culinaryblog_test;Username=postgres;Password=postgres\"\n")
    p_tcmd.add_run("dotnet test culinary-blog/src/backend/tests/CulinaryBlog.IntegrationTests/CulinaryBlog.IntegrationTests.csproj\n-> Kết quả: Passed! 47/47 tests passed (100%).")

    # Lưu tài liệu Word
    out_docx_repo = r"D:\PTUDWEBNC_Nhom14\BaoCao_Lab08_Nhom14.docx"
    out_docx_artifact = r"C:\Users\admin\.gemini\antigravity\brain\9b9cdd9e-8704-4d25-b492-42f59b703114\BaoCao_Lab08_Nhom14.docx"
    doc.save(out_docx_repo)
    doc.save(out_docx_artifact)
    print(f"Report generated successfully:\n1. {out_docx_repo}\n2. {out_docx_artifact}")

if __name__ == "__main__":
    build_report()
