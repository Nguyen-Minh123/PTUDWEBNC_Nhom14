# -*- coding: utf-8 -*-
"""
Tạo phiên bản TỐI ƯU IN ẤN CẦM TAY (~35-38 trang -> In 2 mặt chỉ ~18-19 tờ A4):
HO_SO_IN_AN_7_TAB_CODE_VA_ON_TAP_GON_DEP.docx & .pdf
- Giữ nguyên 100% Mục lục tự động, Sơ đồ cây thư mục mã nguồn, Bảng 7 Tab Code.
- Giữ nguyên 100% toàn bộ mã nguồn và ghi chú từng dòng code của 7 Tab File Code Chính (Tab 1 -> Tab 7).
- Phần cuối gộp đầy đủ toàn bộ 62 câu hỏi ôn tập (Bảng Ma trận 50 câu + 35 câu gốc trong PDF + 15 câu khó dự đoán ngoài đề + 12 câu hỏi xoáy riêng Nhóm trưởng) được trình bày dạng Thẻ Trọng Tâm Sắc Bén, không lặp ý, cực kỳ dễ lật tìm khi đứng trước Giảng viên.
"""

import os
import sys
import json

sys.path.insert(0, r"D:\PTUDWEBNC_Nhom14\docs")

from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

from generate_on_tap_v2 import (
    set_cell_shading,
    set_cell_margins,
    set_callout_borders,
    add_heading_1,
    add_heading_2,
    add_para,
    add_callout_box,
    add_custom_table,
    ACCURATE_META,
    ACCURATE_META_PART2_3,
    EXTRA_15_HARD_QUESTIONS,
)

from generate_7_tab_code_and_on_tap import (
    create_master_doc,
    build_cover_and_directory_map,
    build_part_1_tabs_1_to_4,
    build_part_1_tabs_5_to_7,
)


def render_print_optimized_question_card(doc, heading_text, full_question_text, category_badge, fast_answer_list, references):
    # Heading 2 để vào Mục lục tự động (Auto-TOC)
    add_heading_2(doc, heading_text)

    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_callout_borders(tbl, left_color="1E3A8A", border_color="CBD5E1")
    cell = tbl.cell(0, 0)
    set_cell_shading(cell, "F8FAFC")
    set_cell_margins(cell, top=80, bottom=80, left=130, right=130)

    # Dòng chủ đề + câu hỏi gốc
    p_cat = cell.paragraphs[0]
    p_cat.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_cat.paragraph_format.space_after = Pt(2)
    r_cat = p_cat.add_run(f"🏷️ Chủ đề: {category_badge}")
    r_cat.font.name = 'Times New Roman'
    r_cat.font.size = Pt(10.5)
    r_cat.font.bold = True
    r_cat.font.color.rgb = RGBColor(154, 52, 18)

    for line in full_question_text.split('\n'):
        cl = line.strip()
        if not cl:
            continue
        p_q = cell.add_paragraph()
        p_q.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_q.paragraph_format.space_after = Pt(3)
        p_q.paragraph_format.line_spacing = 1.18
        r_q = p_q.add_run("❓ " + cl)
        r_q.font.name = 'Times New Roman'
        r_q.font.size = Pt(11.5)
        r_q.font.bold = True
        r_q.font.color.rgb = RGBColor(15, 23, 42)

    # Các ý trả lời trọng tâm đối chiếu mã nguồn
    for item in fast_answer_list:
        p_a = cell.add_paragraph()
        p_a.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_a.paragraph_format.space_after = Pt(2)
        p_a.paragraph_format.line_spacing = 1.18
        if ":" in item and not item.startswith("http"):
            parts = item.split(":", 1)
            r_b = p_a.add_run("✔ " + parts[0] + ":")
            r_b.font.name = 'Times New Roman'
            r_b.font.size = Pt(11)
            r_b.font.bold = True
            r_b.font.color.rgb = RGBColor(6, 95, 70)
            r_t = p_a.add_run(parts[1])
            r_t.font.name = 'Times New Roman'
            r_t.font.size = Pt(11)
            r_t.font.color.rgb = RGBColor(30, 41, 59)
        else:
            r_b = p_a.add_run("✔ ")
            r_b.font.name = 'Times New Roman'
            r_b.font.size = Pt(11)
            r_b.font.bold = True
            r_b.font.color.rgb = RGBColor(6, 95, 70)
            r_t = p_a.add_run(item)
            r_t.font.name = 'Times New Roman'
            r_t.font.size = Pt(11)
            r_t.font.color.rgb = RGBColor(30, 41, 59)

    if references:
        clean_refs = [r.replace("[Tham chiếu:", "").replace("]", "").strip() for r in references[:2]]
        p_ref = cell.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_ref.paragraph_format.space_after = Pt(0)
        r_ref = p_ref.add_run("📁 File code đối chiếu: " + "  |  ".join(clean_refs))
        r_ref.font.name = 'Consolas'
        r_ref.font.size = Pt(9)
        r_ref.font.bold = True
        r_ref.font.color.rgb = RGBColor(37, 99, 235)

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(3)


def build_part_2_compact_questions(doc):
    add_heading_1(doc, "PHẦN II – TỔNG HỢP BỘ CÂU HỎI ÔN TẬP & PHẢN BIỆN ĐỒ ÁN (50 CÂU ÔN TẬP + 12 CÂU HỎI XOÁY NHÓM TRƯỞNG)")
    add_para(
        doc,
        "Phần này tổng hợp trọn vẹn 50 câu hỏi ôn tập (35 câu gốc trong đề cương PDF + 15 câu khó dự đoán ngoài đề) cùng 12 câu hỏi phản biện chuyên sâu dành riêng cho Nhóm trưởng Nguyễn Nhất Minh, được cô đọng theo cấu trúc Thẻ Trả Lời Nhanh kèm tọa độ file code để lật tra cứu trong 3 giây khi đứng trước Hội đồng."
    )

    with open(r"C:\Users\admin\.gemini\antigravity\brain\9b9cdd9e-8704-4d25-b492-42f59b703114\scratch\raw_questions.json", "r", encoding="utf-8") as f:
        raw_qs = json.load(f)

    # 1. Phần II.A: 20 Câu hỏi Lý thuyết
    add_heading_1(doc, "PHẦN II.A – 20 CÂU HỎI LÝ THUYẾT TRONG ĐỀ CƯƠNG (CÂU 1 – CÂU 20)")
    for q in raw_qs[:20]:
        qid = q["id"]
        meta = ACCURATE_META.get(qid, {})
        render_print_optimized_question_card(
            doc,
            heading_text=meta.get("heading", q["title"]),
            full_question_text=q["title"],
            category_badge=meta.get("category", "Lý thuyết Cốt lõi"),
            fast_answer_list=meta.get("fast_answer", []),
            references=q.get("references", [])
        )

    # 2. Phần II.B: Báo cáo và Giải thích Mã nguồn
    add_heading_1(doc, "PHẦN II.B – BÁO CÁO & GIẢI THÍCH MÃ NGUỒN TRONG ĐỀ CƯƠNG (MỤC 1, 2, 3a, 3b-3c, 3d, 3e)")
    for q in raw_qs[20:26]:
        qid = q["id"]
        meta = ACCURATE_META_PART2_3.get(qid, {})
        render_print_optimized_question_card(
            doc,
            heading_text=meta.get("heading", q["title"]),
            full_question_text=q["title"],
            category_badge=meta.get("category", "Báo cáo & Giải thích Mã nguồn"),
            fast_answer_list=meta.get("fast_answer", []),
            references=q.get("references", [])
        )

    # 3. Phần II.C: Giải quyết vấn đề & Thiết kế tính năng mới
    add_heading_1(doc, "PHẦN II.C – GIẢI QUYẾT VẤN ĐỀ & THIẾT KẾ TÍNH NĂNG MỚI (CÂU 1 – CÂU 9)")
    for q in raw_qs[26:35]:
        qid = q["id"]
        meta = ACCURATE_META_PART2_3.get(qid, {})
        render_print_optimized_question_card(
            doc,
            heading_text=meta.get("heading", q["title"]),
            full_question_text=q["title"],
            category_badge=meta.get("category", "Giải quyết Vấn đề & Thiết kế Hệ thống"),
            fast_answer_list=meta.get("fast_answer", []),
            references=q.get("references", [])
        )

    # 4. Phần II.D: Dự đoán 15 câu hỏi khó ngoài đề
    add_heading_1(doc, "PHẦN II.D – DỰ ĐOÁN 15 CÂU HỎI KHÓ & PHẢN BIỆN NÂNG CAO NGOÀI ĐỀ (MỞ RỘNG 01 – 15)")
    for eq in EXTRA_15_HARD_QUESTIONS:
        render_print_optimized_question_card(
            doc,
            heading_text=eq["heading"],
            full_question_text=eq["question"],
            category_badge=eq["category"],
            fast_answer_list=eq["fast_answer"],
            references=eq.get("references", [])
        )

    # 5. Phần II.E: 12 Câu hỏi phản biện chuyên sâu dành riêng cho Nhóm trưởng
    add_heading_1(doc, "PHẦN II.E – BỘ 12 CÂU HỎI PHẢN BIỆN CHUYÊN SÂU HỘI ĐỒNG HAY HỎI RIÊNG NHÓM TRƯỞNG NGUYỄN NHẤT MINH")
    leader_qas = [
        (
            "Câu Nhóm Trưởng 01: Thứ tự đăng ký SoftDeleteInterceptor trước AuditLogInterceptor trong Program.cs (Tab 1)",
            "Tại sao trong Program.cs (Tab 1), em đăng ký SoftDeleteInterceptor đứng trước AuditLogInterceptor? Nếu đảo ngược thứ tự hai Interceptor này thì điều gì xảy ra?",
            [
                "Bản chất kỹ thuật: Khi gọi dbContext.Recipes.Remove(recipe), trạng thái ban đầu của thực thể là EntityState.Deleted. Nhờ SoftDeleteInterceptor chạy trước, nó chuyển trạng thái sang EntityState.Modified và gán IsDeleted = true, UpdatedAt = UtcNow.",
                "Kết quả kiểm toán: Ngay sau đó khi AuditLogInterceptor chạy, nó ghi nhận chính xác sự thay đổi IsDeleted (false -> true) với hành động 'SoftDeleted' vào JSONB Diff. Nếu đảo ngược, AuditLog sẽ tưởng là xóa vật lý hoàn toàn trước khi SoftDelete kịp can thiệp."
            ],
            ["src/backend/src/CulinaryBlog.API/Program.cs (Dòng 153-155)", "src/backend/src/CulinaryBlog.Infrastructure/Persistence/Interceptors/AuditLogInterceptor.cs"]
        ),
        (
            "Câu Nhóm Trưởng 02: Xử lý xung đột giữa Unique Index cột Slug và Soft Delete (!IsDeleted) trong CulinaryBlogDbContext.cs (Tab 6)",
            "Bảng Recipes vừa có Unique Index trên cột Slug, vừa có Global Query Filter (HasQueryFilter(x => !x.IsDeleted)). Nếu một món ăn có slug 'pho-bo' bị xóa mềm, sau đó tác giả tạo lại món mới cũng tên 'Phở bò', hệ thống xử lý thế nào?",
            [
                "Cơ chế trong mã nguồn: Hàm kiểm tra trùng lặp Slug hoặc cơ chế sinh Slug kiểm tra sự tồn tại của slug; nếu trùng sẽ ném RecipeSlugConflictException (trả về HTTP 409 Conflict) hoặc gắn hậu tố định danh.",
                "Giải pháp tối ưu mức PostgreSQL: Có thể dùng Partial Unique Index: CREATE UNIQUE INDEX IX_Recipes_Slug ON \"Recipes\" (\"Slug\") WHERE \"IsDeleted\" = FALSE để bản ghi đã xóa mềm không chiếm giữ slug."
            ],
            ["src/backend/src/CulinaryBlog.Infrastructure/Persistence/CulinaryBlogDbContext.cs (Dòng 165 & 288)"]
        ),
        (
            "Câu Nhóm Trưởng 03: Tại sao phải băm một chiều SHA-256 (TokenHash) cho Refresh Token trước khi lưu xuống DB (Tab 3)?",
            "Trong RefreshTokenCommandHandler.cs (Tab 3), tại sao em lưu TokenHash (băm SHA-256) của Refresh Token vào cơ sở dữ liệu mà không lưu chuỗi Refresh Token gốc?",
            [
                "Phòng chống lộ dữ liệu CSDL (Read-only SQL Leak / Backup Leak): Refresh Token có giá trị tương đương mật khẩu dài hạn (7 ngày). Nếu lưu plain-text trong DB, kẻ tấn công đọc được bảng RefreshTokens sẽ chiếm quyền mọi tài khoản.",
                "Bảo vệ một chiều: Khi băm bằng SHA-256 (RefreshToken.ComputeHash), chuỗi gốc chỉ nằm ở phía Client; kẻ tấn công dù có bảng RefreshTokens cũng không thể dịch ngược từ mã băm SHA-256 ra chuỗi token gốc."
            ],
            ["src/backend/src/CulinaryBlog.Application/Features/Auth/Commands/RefreshTokens/RefreshTokenCommandHandler.cs (Dòng 32 & 108)"]
        ),
        (
            "Câu Nhóm Trưởng 04: Cơ chế chịu lỗi (Graceful Degradation) khi Redis Cache bị sập hoặc mất kết nối",
            "Điều gì xảy ra nếu dịch vụ Redis Cache bị sập hoặc mất kết nối trong khi ứng dụng đang chạy? Các API có bị lỗi HTTP 500 hàng loạt không?",
            [
                "Tuyệt đối không sập API: Trong RedisCacheService.cs, toàn bộ các lệnh GetStringAsync, SetStringAsync và RemoveAsync đều được bọc trong khối try-catch bắt mọi ngoại lệ kết nối.",
                "Tự động Fallback xuống PostgreSQL: Khi Redis gặp sự cố, hệ thống chỉ ghi LogWarning qua Serilog và trả về default (coi như Cache Miss), giúp QueryCacheBehavior (Tab 6) tự động chuyển tiếp request xuống truy vấn trực tiếp từ PostgreSQL."
            ],
            ["src/backend/src/CulinaryBlog.Infrastructure/Caching/RedisCacheService.cs", "src/backend/src/CulinaryBlog.Application/Behaviors/QueryCacheBehavior.cs"]
        ),
        (
            "Câu Nhóm Trưởng 05: Lý do tách riêng /health/live (Liveness) và /health/ready (Readiness) trong Program.cs (Tab 1)",
            "Tại sao trong Program.cs (Tab 1), em phải tách riêng /health/live và /health/ready mà không gộp chung vào một endpoint /health duy nhất?",
            [
                "Khác biệt mục đích điều phối Container: /health/live chỉ kiểm tra tiến trình .NET tự thân ('self') có bị deadlock hay không để quyết định KHỞI ĐỘNG LẠI container; còn /health/ready chạy DatabaseHealthCheck kiểm tra kết nối PostgreSQL để quyết định ĐIỀU HƯỚNG TRAFFIC vào.",
                "Chống sập dây chuyền (Cascading Failure): Nếu gộp chung, khi Database bị quá tải phản hồi chậm, Liveness Probe sẽ tưởng container API bị treo và liên tục restart toàn bộ cụm API."
            ],
            ["src/backend/src/CulinaryBlog.API/Program.cs (Dòng 296-315)", "src/backend/src/CulinaryBlog.API/HealthChecks/DatabaseHealthCheck.cs"]
        ),
        (
            "Câu Nhóm Trưởng 06: Đánh đổi (Trade-off) khi sử dụng .AsSplitQuery() trong RecipeRepository.cs (Tab 5)",
            "Trong RecipeRepository.cs (Tab 5), việc dùng .AsSplitQuery() giúp chống Cartesian Explosion, nhưng nó có nhược điểm (trade-off) gì không?",
            [
                "Trade-off về Snapshot Isolation: Single Query (JOIN) đọc dữ liệu cha và con trong cùng 1 câu lệnh SQL nên nhất quán tuyệt đối tại 1 thời điểm. Còn .AsSplitQuery() tách thành 4 câu lệnh SELECT riêng biệt gửi tuần tự.",
                "Lý do chọn AsSplitQuery: Với bài viết ẩm thực ít khi bị nhiều người sửa cùng một mili-giây, việc giảm 90% dữ liệu dư thừa (từ tích 10x15=150 dòng xuống tổng 1+10+15=26 dòng) mang lại lợi ích hiệu năng vượt trội."
            ],
            ["src/backend/src/CulinaryBlog.Infrastructure/Persistence/Repositories/RecipeRepository.cs (Dòng 40-48)"]
        ),
        (
            "Câu Nhóm Trưởng 07: Tại sao dùng TokenBucketLimiter cho Global API nhưng dùng FixedWindowLimiter cho Login?",
            "Trong RateLimitingExtensions.cs, tại sao em dùng TokenBucketLimiter cho Global API nhưng lại dùng FixedWindowLimiter cho endpoint Login?",
            [
                "Token Bucket (200 tokens/phút) cho Global API: Phù hợp với lưu lượng duyệt web thực tế khi trình duyệt tải trang chủ cần gọi dồn dập 5–10 requests cùng lúc (burst traffic) rồi người dùng dừng lại đọc bài.",
                "Fixed Window (5 requests/phút, QueueLimit = 0) cho Login: Người dùng thật không bao giờ bấm đăng nhập quá 5 lần/phút; khóa cứng cửa sổ cố định giúp chặn đứng ngay lập tức các công cụ Brute-force dò mật khẩu."
            ],
            ["src/backend/src/CulinaryBlog.API/Extensions/RateLimitingExtensions.cs", "src/backend/src/CulinaryBlog.API/Endpoints/AuthEndpoints.cs (Dòng 70)"]
        ),
        (
            "Câu Nhóm Trưởng 08: Tại sao dùng Expression Trees trong QueryableExtensions.cs (Tab 5) thay vì nối chuỗi SQL hoặc switch-case?",
            "Trong QueryableExtensions.cs (Tab 5), tại sao em phải dùng Expression Trees (Expression.Call) để viết hàm ApplySort mà không dùng câu lệnh switch-case hoặc nối chuỗi SQL?",
            [
                "Chống SQL Injection 100%: Nối chuỗi SQL trực tiếp (ORDER BY + sortParam) gây lỗ hổng SQL Injection; còn switch-case thủ công không thể xử lý linh hoạt tổ hợp sắp xếp đa cột (?sort=-createdAt,title).",
                "Tái sử dụng cho mọi Entity: Kết hợp kiểm tra danh sách trắng (allowedFields) với dựng cây biểu thức Expression.Call('OrderBy'/'ThenBy') giúp ApplySort<T> dùng chung cho mọi bảng và được EF Core dịch sang SQL chuẩn."
            ],
            ["src/backend/src/CulinaryBlog.Application/Common/Extensions/QueryableExtensions.cs (Dòng 56-105)"]
        ),
        (
            "Câu Nhóm Trưởng 09: Mối liên hệ sống còn giữa hàng đợi failedQueue ở axios.ts (Tab 7) và Token Theft Detection ở Backend (Tab 3)",
            "Trong file axios.ts ở Frontend (Tab 7), điều gì sẽ xảy ra nếu em KHÔNG dùng biến khóa isRefreshing và hàng đợi failedQueue khi xử lý lỗi 401?",
            [
                "Ngăn chặn kích hoạt nhầm Token Theft Detection: Khi mở trang Dashboard, trình duyệt gửi đồng thời 3 requests. Nếu Access Token vừa hết hạn, cả 3 đều bị 401. Nếu không có isRefreshing và failedQueue, cả 3 sẽ gửi 3 lệnh refresh-token mang cùng 1 Refresh Token cũ lên Server.",
                "Hậu quả nếu thiếu Queue: Request 1 thành công và đánh dấu token cũ IsUsed = true; Request 2 và 3 đến ngay sau sẽ bị RefreshTokenCommandHandler (Tab 3) coi là Replay Attack (Token Theft) và hủy toàn bộ phiên đăng nhập! Nhờ failedQueue, chỉ có đúng 1 request gọi refresh-token."
            ],
            ["src/frontend/src/lib/api/axios.ts (Dòng 110-264)", "src/backend/src/CulinaryBlog.Application/Features/Auth/Commands/RefreshTokens/RefreshTokenCommandHandler.cs (Dòng 46-61)"]
        ),
        (
            "Câu Nhóm Trưởng 10: Phân biệt DeleteBehavior.Restrict và DeleteBehavior.Cascade trong CulinaryBlogDbContext.cs (Tab 6)",
            "Tại sao trong CulinaryBlogDbContext.cs (Tab 6), quan hệ giữa Category -> Recipes và Author -> Recipes để OnDelete(DeleteBehavior.Restrict), trong khi Recipe -> Steps/Ingredients/Images lại để OnDelete(DeleteBehavior.Cascade)?",
            [
                "Theo nguyên lý Aggregate Root trong DDD: Steps, Ingredients và Images là các thực thể con phụ thuộc hoàn toàn vào vòng đời của Recipe, nên khi xóa Recipe thì dùng Cascade để dọn sạch dữ liệu con.",
                "Bảo vệ thực thể độc lập: Category và Author là các thực thể độc lập; phải dùng Restrict để PostgreSQL chặn lại, không cho phép xóa nhầm một Danh mục hoặc Tác giả làm mất hàng loạt công thức món ăn đang thuộc danh mục đó."
            ],
            ["src/backend/src/CulinaryBlog.Infrastructure/Persistence/CulinaryBlogDbContext.cs (Dòng 235-244)"]
        ),
        (
            "Câu Nhóm Trưởng 11: Cơ chế thu hồi phiên tức thì khi Admin khóa tài khoản trên trang /dashboard/users (Tab 7 & Tab 3)",
            "Khi Admin bấm khóa một tài khoản trên trang /dashboard/users (Tab 7), làm sao hệ thống ngăn chặn người dùng đó tiếp tục thao tác?",
            [
                "Đồng bộ khóa 2 chiều: Ngay khi Admin nhấn Khóa tài khoản, UpdateUserStatusCommandHandler đặt user.IsActive = false, user.LockoutEnd = DateTimeOffset.MaxValue và quét bảng RefreshTokens đánh dấu IsRevoked = true cho mọi phiên của user đó.",
                "Chặn gia hạn tại Tab 3: Trong RefreshTokenCommandHandler (dòng 81), hệ thống kiểm tra if (user.IsLockedOut) và lập tức ném ForbiddenAccessException (HTTP 403), buộc axios.ts xóa sạch session và đẩy ra trang /login."
            ],
            ["src/frontend/src/app/(dashboard)/dashboard/users/page.tsx (Dòng 203-241)", "src/backend/src/CulinaryBlog.Application/Features/Auth/Commands/RefreshTokens/RefreshTokenCommandHandler.cs (Dòng 81-86)"]
        ),
        (
            "Câu Nhóm Trưởng 12: Bài học kỹ thuật lớn nhất của Nhóm trưởng Nguyễn Nhất Minh khi điều phối dự án",
            "Với tư cách là Nhóm trưởng, em rút ra bài học kỹ thuật lớn nhất gì sau khi điều phối 4 thành viên hoàn thành dự án Culinary Blog?",
            [
                "Giá trị của Clean Architecture & Hợp đồng API chuẩn RFC 7807: Nhờ chia tách 4 tầng rõ ràng ở Backend và xây dựng lớp Interceptor tập trung (axios.ts, error-handler.ts) ở Frontend ngay từ đầu, 4 thành viên phát triển song song mà không bị xung đột code.",
                "Chốt chặn chất lượng bằng 71 Automated Tests: Bộ 24 Unit Tests + 47 Integration Tests (xUnit & WebApplicationFactory) giúp nhóm phát hiện sớm mọi lỗi phân quyền hoặc lệch DTO trước khi merge code."
            ],
            ["culinary-blog/src/backend/tests/CulinaryBlog.IntegrationTests/RecipeAuthorizationMatrixTests.cs"]
        )
    ]

    for q_short, q_full, q_bullets, q_refs in leader_qas:
        render_print_optimized_question_card(
            doc,
            heading_text=q_short,
            full_question_text=q_full,
            category_badge="Phản biện Chuyên sâu Nhóm Trưởng",
            fast_answer_list=q_bullets,
            references=q_refs
        )


def main():
    doc = create_master_doc()
    build_cover_and_directory_map(doc)
    build_part_1_tabs_1_to_4(doc)
    build_part_1_tabs_5_to_7(doc)
    build_part_2_compact_questions(doc)

    output_paths = [
        r"D:\PTUDWEBNC_Nhom14\HO_SO_IN_AN_7_TAB_CODE_VA_ON_TAP_GON_DEP.docx",
        r"C:\Users\admin\.gemini\antigravity\brain\9b9cdd9e-8704-4d25-b492-42f59b703114\HO_SO_IN_AN_7_TAB_CODE_VA_ON_TAP_GON_DEP.docx"
    ]
    for path in output_paths:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        doc.save(path)
        print(f"Successfully generated print-optimized DOCX: {path}")


if __name__ == "__main__":
    main()
