# -*- coding: utf-8 -*-
"""
Script tạo Slide thuyết trình báo cáo cuối kỳ PowerPoint (.pptx) cho Nhóm 14
Đề tài: Nền tảng Chia sẻ & Khám phá Công thức Ẩm thực Trực tuyến (Culinary Blog)
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

SCREENSHOTS_DIR = r"D:\PTUDWEBNC_Nhom14\docs\screenshots"
OUTPUT_PPTX = r"D:\PTUDWEBNC_Nhom14\Slide_BaoCao_CuoiKy_CulinaryBlog_Nhom14.pptx"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

COLOR_DARK = RGBColor(28, 25, 23)       # Stone 900
COLOR_AMBER = RGBColor(217, 119, 6)     # Amber 600
COLOR_AMBER_LIGHT = RGBColor(254, 243, 199)
COLOR_WHITE = RGBColor(255, 255, 255)
COLOR_MUTED = RGBColor(87, 83, 78)
COLOR_BG = RGBColor(250, 250, 249)

def add_header(slide, title_text, subtitle_text=""):
    # Top accent bar
    bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.333), Inches(0.15))
    bar.fill.solid()
    bar.fill.fore_color.rgb = COLOR_AMBER
    bar.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(0.6), Inches(0.35), Inches(12.1), Inches(1.0))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = COLOR_DARK
    p.font.name = "Arial"

    if subtitle_text:
        p2 = tf.add_paragraph()
        p2.text = subtitle_text
        p2.font.size = Pt(14)
        p2.font.color.rgb = COLOR_AMBER
        p2.font.bold = True
        p2.font.name = "Arial"

# ==============================================================================
# SLIDE 1: TRANG BÌA
# ==============================================================================
slide1 = prs.slides.add_slide(prs.slide_layouts[6])
bg1 = slide1.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
bg1.fill.solid()
bg1.fill.fore_color.rgb = COLOR_DARK
bg1.line.fill.background()

tb1 = slide1.shapes.add_textbox(Inches(1.0), Inches(1.0), Inches(11.3), Inches(5.5))
tf1 = tb1.text_frame
tf1.word_wrap = True

lines1 = [
    ("TRƯỜNG ĐẠI HỌC KHOA HỌC TỰ NHIÊN - ĐHQG-HCM", Pt(16), COLOR_AMBER, True),
    ("KHOA CÔNG NGHỆ THÔNG TIN - BỘ MÔN CÔNG NGHỆ PHẦN MỀM", Pt(14), COLOR_WHITE, False),
    ("", Pt(12), COLOR_WHITE, False),
    ("BÁO CÁO ĐỒ ÁN CUỐI KỲ (LAB 01 - LAB 08)", Pt(20), COLOR_AMBER, True),
    ("NỀN TẢNG CHIA SẺ & KHÁM PHÁ CÔNG THỨC ẨM THỰC\nCULINARY BLOG (.NET 10 + NEXT.JS 16)", Pt(34), COLOR_WHITE, True),
    ("", Pt(10), COLOR_WHITE, False),
    ("Nhóm thực hiện: Nhóm 14", Pt(18), COLOR_AMBER, True),
    ("1. Nguyễn Nhất Minh (2312690) – Trưởng nhóm, Backend Architecture, Security, User Admin", Pt(14), COLOR_WHITE, False),
    ("2. Bùi Trung Hiếu (2312611) – Frontend Lead, Recipe Wizard, Lifecycle, Cooking Mode", Pt(14), COLOR_WHITE, False),
    ("3. Phan Thanh Huy (2312634) – DevOps, Audit Logging Interceptor, Automated Testing", Pt(14), COLOR_WHITE, False),
    ("4. Nguyễn Thế Khải (2312640) – Database & FTS GIN Index, MinIO S3, Category Admin", Pt(14), COLOR_WHITE, False),
]
for idx, (text, size, color, bold) in enumerate(lines1):
    p = tf1.paragraphs[0] if idx == 0 else tf1.add_paragraph()
    p.text = text
    p.font.size = size
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = "Arial"
    p.space_after = Pt(6)

# ==============================================================================
# SLIDE 2: TỔNG QUAN KIẾN TRÚC KỸ THUẬT & DỮ LIỆU THỰC TẾ
# ==============================================================================
slide2 = prs.slides.add_slide(prs.slide_layouts[6])
add_header(slide2, "1. Tổng Quan Kiến Trúc Kỹ Thuật & Quy Mô Dữ Liệu Thực Tế", "Tuân thủ đặc tả SRS v1.0.0 • Clean Architecture • CQRS • Next.js 16 App Router")

tb2 = slide2.shapes.add_textbox(Inches(0.6), Inches(1.5), Inches(12.1), Inches(5.5))
tf2 = tb2.text_frame
tf2.word_wrap = True
bullets2 = [
    "• Backend (.NET 10 Minimal APIs): Clean Architecture 4 tầng (Domain, Application, Infrastructure, API), CQRS với MediatR, FluentValidation, Global Exception Handler chuẩn RFC 7807 ProblemDetails, EF Core 10.",
    "• Frontend (Next.js 16 App Router): React 19, TypeScript, Tailwind CSS, shadcn/ui, Zustand Store, TanStack Query v5, Axios Silent Token Refresh Interceptor.",
    "• Cơ sở dữ liệu & Tìm kiếm (PostgreSQL 16): Tích hợp extension unaccent và chỉ mục GIN Index trên SearchVector hỗ trợ Full-Text Search tiếng Việt có dấu & không dấu siêu tốc.",
    "• Bảo mật & Lưu trữ (Redis 7, JWT & MinIO S3): Refresh Token Rotation SHA-256, Token Theft Detection, chống lỗ hổng BOLA (OWASP API1), lưu trữ ảnh MinIO S3 & Audit Log JSONB Diff.",
    "• Dữ liệu ẩm thực Việt Nam thực tế 100% (Tham khảo Điện Máy Xanh - Vào Bếp):",
    "   ✔ 12 Chuyên mục món ăn (Category) có đầy đủ mô tả, đường dẫn Slug và ảnh đại diện.",
    "   ✔ 55 Công thức món ăn (Recipe) truyền thống & hiện đại Việt Nam (loại bỏ hoàn toàn dữ liệu ngẫu nhiên).",
    "   ✔ Mỗi món ăn có 5–7 nguyên liệu định lượng chuẩn, 4 bước chế biến kèm đồng hồ hẹn giờ, hình ảnh minh họa và 6 chỉ số dinh dưỡng."
]
for idx, b in enumerate(bullets2):
    p = tf2.paragraphs[0] if idx == 0 else tf2.add_paragraph()
    p.text = b
    p.font.size = Pt(16)
    p.font.bold = b.startswith("• Dữ liệu") or b.startswith("   ✔")
    p.font.color.rgb = COLOR_AMBER if b.startswith("   ✔") else COLOR_DARK
    p.font.name = "Arial"
    p.space_after = Pt(10)

# ==============================================================================
# SLIDE 3: BẢNG PHÂN CÔNG CÔNG VIỆC & KẾT QUẢ NGHIỆM THU (LAB 01 - LAB 08)
# ==============================================================================
slide3 = prs.slides.add_slide(prs.slide_layouts[6])
add_header(slide3, "2. Bảng Phân Công Công Việc & Kết Quả Thực Hiện (Lab 01 - Lab 08)", "100% Hoàn thành và hợp nhất trên nhánh main chính thức")

rows_data = [
    ["Thành viên", "Mã số SV", "Các hạng mục phụ trách xuyên suốt Lab 01 - Lab 08", "Kết quả"],
    ["Nguyễn Nhất Minh\n(Trưởng nhóm)", "2312690", "• Kiến trúc Clean Architecture 4 tầng, CQRS MediatR, RFC 7807\n• Bảo mật JWT, Refresh Token Rotation, chống BOLA, Google OAuth\n• Quên/Đổi mật khẩu HMAC-SHA256, Quản trị Users & Trang Tác giả", "100%\nHoàn thành"],
    ["Bùi Trung Hiếu\n(Frontend Lead)", "2312611", "• Khung giao diện Next.js 16 App Router, shadcn/ui, Trang chủ & Khám phá\n• Trang Chi tiết Công thức, Bộ tính khẩu phần động & 6 chỉ số dinh dưỡng\n• Form Recipe Wizard 4 bước, Vòng đời trạng thái & Chế độ Cooking Mode", "100%\nHoàn thành"],
    ["Phan Thanh Huy\n(DevOps & QA)", "2312634", "• Docker multi-stage build, Docker Compose (Postgres, Redis, MinIO)\n• EF Core SaveChangesInterceptor tự động ghi Audit Log Diff JSONB\n• Trang Quản trị Audit Logs & 71 bài kiểm thử tự động (Unit + Integration)", "100%\nHoàn thành"],
    ["Nguyễn Thế Khải\n(Data & Storage)", "2312640", "• Thiết kế CSDL, PostgreSQL unaccent Full-Text Search & GIN Index\n• Tối ưu truy vấn AsNoTracking/AsSplitQuery, Redis Distributed Cache\n• Tích hợp MinIO S3 Object Storage, CRUD Quản trị Danh mục & Seed 55 món", "100%\nHoàn thành"],
]

table_shape = slide3.shapes.add_table(5, 4, Inches(0.6), Inches(1.5), Inches(12.1), Inches(5.3))
table = table_shape.table
table.columns[0].width = Inches(2.3)
table.columns[1].width = Inches(1.3)
table.columns[2].width = Inches(6.9)
table.columns[3].width = Inches(1.6)

for r_idx, row in enumerate(rows_data):
    for c_idx, val in enumerate(row):
        cell = table.cell(r_idx, c_idx)
        cell.text = val
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(13 if r_idx > 0 else 14)
            p.font.bold = (r_idx == 0 or c_idx in (0, 3))
            p.font.name = "Arial"
            if r_idx == 0:
                p.font.color.rgb = COLOR_WHITE
            elif c_idx == 3:
                p.font.color.rgb = COLOR_AMBER
            else:
                p.font.color.rgb = COLOR_DARK
        if r_idx == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = COLOR_DARK

# ==============================================================================
# SLIDES 4 - 11: DEMO HÌNH ẢNH SẢN PHẨM THỰC TẾ
# ==============================================================================
demo_slides = [
    (
        "3. Demo Sản Phẩm: Trang Chủ & Khám Phá 55 Công Thức Thực Tế",
        "Giao diện trực quan với 12 chuyên mục nổi bật, bộ lọc đa tiêu chí và tìm kiếm không dấu",
        "01_home_page.png",
        [
            "• Hiển thị 12 chuyên mục ẩm thực Việt Nam (Món Nước, Món Cơm, Món Kho, Món Canh, Món Xào, Món Nướng, Món Chiên, Món Gỏi, Món Lẩu, Món Chay, Bánh Ngọt, Thức Uống).",
            "• Kho 55 công thức thật 100% tham khảo từ Điện Máy Xanh Vào Bếp.",
            "• Tìm kiếm tức thời hỗ trợ tiếng Việt có dấu và không dấu.",
            "• Bộ lọc kết hợp theo Chuyên mục, Độ khó và Thời gian nấu."
        ]
    ),
    (
        "4. Demo Sản Phẩm: Danh Mục Khám Phá & Tạo Công Thức Đa Bước",
        "Recipe Wizard 4 bước tích hợp tải ảnh MinIO S3, định lượng nguyên liệu và 6 chỉ số dinh dưỡng",
        "03_create_recipe_wizard.png",
        [
            "• Bước 1: Nhập thông tin chung, thời gian chuẩn bị/nấu, khẩu phần và 6 chỉ số dinh dưỡng (Calories, Protein, Carbs, Fat, Fiber, Sodium).",
            "• Bước 2: Thêm danh sách nguyên liệu động kèm số lượng, đơn vị và ghi chú sơ chế.",
            "• Bước 3: Biên soạn từng bước chế biến chi tiết kèm hẹn giờ (Timer).",
            "• Bước 4: Tải ảnh món ăn trực tiếp lên MinIO S3 và xuất bản."
        ]
    ),
    (
        "5. Demo Sản Phẩm: Đăng Nhập Demo 1-Click & Quản Trị Người Dùng",
        "Tiện ích Demo 1-Click chấm điểm nhanh & Quản trị phân quyền RBAC / Khóa tài khoản",
        "04_admin_user_management.png",
        [
            "• Trang /login tích hợp nút Demo 1-Click cho phép đăng nhập nhanh vào vai trò Admin hoặc Author (Đầu bếp).",
            "• Trang /dashboard/users cho phép Admin tìm kiếm, lọc người dùng theo vai trò và trạng thái.",
            "• Đổi quyền hạn (Admin / Author / User) trực tiếp.",
            "• Khóa tài khoản vi phạm đồng thời tự động thu hồi toàn bộ Refresh Token đang hoạt động."
        ]
    ),
    (
        "6. Demo Sản Phẩm: Quản Trị 12 Danh Mục & Nhật Ký Audit Logs",
        "Quản lý chuyên mục món ăn (/dashboard/categories) & Truy vết JSONB Diff (/dashboard/logs)",
        "05_admin_category_management.png",
        [
            "• Quản trị đầy đủ 12 chuyên mục ẩm thực: Thêm mới, chỉnh sửa tên/slug/thứ tự, tải ảnh bìa danh mục lên MinIO S3.",
            "• Bảo vệ toàn vẹn khóa ngoại: Chặn xóa danh mục đang chứa công thức và trả về thông báo chuẩn RFC 7807 ProblemDetails.",
            "• EF Core AuditLogInterceptor tự động ghi lại mọi thao tác Create/Update/Delete với bảng so sánh OldValues vs NewValues (JSONB)."
        ]
    ),
    (
        "7. Demo Sản Phẩm: Cộng Đồng Tác Giả, Tài Liệu API Scalar & 71 Bài Test",
        "Vinh danh đầu bếp (/authors), OpenAPI 3.1 Scalar (/scalar/v1) & 100% Automated Tests Passed",
        "11_test_suite_passed.png",
        [
            "• Trang /authors vinh danh các đầu bếp kèm thống kê chính xác số lượng công thức đã xuất bản (25, 15, 10, 5 món).",
            "• Tài liệu API tương tác Scalar UI tại /scalar/v1 cho hơn 40 endpoints.",
            "• Hệ thống kiểm thử tự động toàn diện đạt 71/71 bài test Passed (100%): 24 Unit Tests + 47 Integration Tests với Testcontainers."
        ]
    )
]

for title, sub, img_name, bullets in demo_slides:
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(sl, title, sub)

    img_path = os.path.join(SCREENSHOTS_DIR, img_name)
    if os.path.exists(img_path):
        sl.shapes.add_picture(img_path, Inches(0.6), Inches(1.55), width=Inches(6.6))

    tb = sl.shapes.add_textbox(Inches(7.5), Inches(1.55), Inches(5.2), Inches(5.3))
    tf = tb.text_frame
    tf.word_wrap = True
    for idx, b in enumerate(bullets):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.text = b
        p.font.size = Pt(15)
        p.font.color.rgb = COLOR_DARK
        p.font.name = "Arial"
        p.space_after = Pt(12)

prs.save(OUTPUT_PPTX)
print(f"Successfully generated PowerPoint presentation: {OUTPUT_PPTX}")
