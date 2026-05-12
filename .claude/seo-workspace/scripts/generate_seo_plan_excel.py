"""Tạo file Excel tổng kết SEO plan cho dsg-tech.com."""
import sys
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import (
    PatternFill, Font, Alignment, Border, Side, GradientFill
)
from openpyxl.utils import get_column_letter
from openpyxl.styles.numbers import FORMAT_TEXT

# ── Palette ──────────────────────────────────────────────────────────────────
C_NAVY    = "1F3864"   # header chính
C_BLUE    = "2E75B6"   # header phụ
C_LBLUE   = "D6E4F0"   # row chẵn
C_WHITE   = "FFFFFF"
C_GREEN   = "375623"   # ✅
C_LGREEN  = "E2EFDA"   # row done
C_ORANGE  = "C55A11"   # ⏳
C_LORANGE = "FCE4D6"   # row pending
C_YELLOW  = "FFF2CC"   # P1
C_RED     = "FF0000"
C_GRAY    = "F2F2F2"
C_DGRAY   = "595959"

BASE_DIR  = Path(__file__).parent.parent
OUTPUT    = BASE_DIR / "output"
ARTICLES  = OUTPUT / "articles"
BRIEFS    = OUTPUT / "briefs"
REPORTS   = OUTPUT / "reports"

# ── Helpers ───────────────────────────────────────────────────────────────────

def hdr(wb, txt, bold=True, color=C_WHITE, bg=C_NAVY, sz=11, wrap=False, align="center"):
    ft = Font(bold=bold, color=color, size=sz, name="Calibri")
    fill = PatternFill("solid", fgColor=bg)
    al = Alignment(horizontal=align, vertical="center", wrap_text=wrap)
    cell = wb.active  # dummy — will be replaced
    cell.font = ft; cell.fill = fill; cell.alignment = al
    return ft, fill, al

def apply(cell, txt="", bold=False, color=C_DGRAY, bg=C_WHITE, sz=10,
          wrap=False, align="left", link=None, italic=False, num_format=None):
    cell.value = txt
    cell.font  = Font(bold=bold, color=color, size=sz, name="Calibri",
                      italic=italic, underline="single" if link else None)
    cell.fill  = PatternFill("solid", fgColor=bg)
    cell.alignment = Alignment(horizontal=align, vertical="center",
                               wrap_text=wrap)
    thin = Side(style="thin", color="D9D9D9")
    cell.border = Border(left=thin, right=thin, top=thin, bottom=thin)
    if link:
        cell.hyperlink = link
        cell.font = Font(bold=bold, color="0563C1", size=sz, name="Calibri",
                         underline="single")
    if num_format:
        cell.number_format = num_format

def header_row(ws, row, cols, bg=C_NAVY, color=C_WHITE, sz=10, bold=True):
    thin = Side(style="thin", color="AAAAAA")
    for col, txt in enumerate(cols, 1):
        c = ws.cell(row=row, column=col, value=txt)
        c.font  = Font(bold=bold, color=color, size=sz, name="Calibri")
        c.fill  = PatternFill("solid", fgColor=bg)
        c.alignment = Alignment(horizontal="center", vertical="center",
                                wrap_text=True)
        c.border = Border(left=thin, right=thin, top=thin, bottom=thin)

def set_col_widths(ws, widths):
    for col, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(col)].width = w

def freeze(ws, cell="A2"):
    ws.freeze_panes = cell

def title_block(ws, row, title, subtitle, bg=C_NAVY):
    ws.row_dimensions[row].height = 30
    c = ws.cell(row=row, column=1, value=title)
    c.font  = Font(bold=True, color=C_WHITE, size=14, name="Calibri")
    c.fill  = PatternFill("solid", fgColor=bg)
    c.alignment = Alignment(horizontal="left", vertical="center")
    ws.merge_cells(start_row=row, start_column=1,
                   end_row=row, end_column=ws.max_column or 10)
    ws.row_dimensions[row+1].height = 18
    c2 = ws.cell(row=row+1, column=1, value=subtitle)
    c2.font  = Font(color=C_DGRAY, size=9, italic=True, name="Calibri")
    c2.fill  = PatternFill("solid", fgColor=C_GRAY)
    c2.alignment = Alignment(horizontal="left", vertical="center")
    ws.merge_cells(start_row=row+1, start_column=1,
                   end_row=row+1, end_column=ws.max_column or 10)

# ── Sheet 1: Tổng Quan ────────────────────────────────────────────────────────

def sheet_tong_quan(wb):
    ws = wb.active
    ws.title = "Tổng Quan"
    ws.sheet_view.showGridLines = False

    # Title
    ws.merge_cells("A1:H1")
    c = ws["A1"]
    c.value = "SEO MASTER PLAN — dsg-tech.com / Phòng Họp Trực Tuyến"
    c.font  = Font(bold=True, color=C_WHITE, size=16, name="Calibri")
    c.fill  = PatternFill("solid", fgColor=C_NAVY)
    c.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 36

    ws.merge_cells("A2:H2")
    c = ws["A2"]
    c.value = "Domain: dsg-tech.com  |  Section: /giai-phap/phong-hop-truc-tuyen/  |  Ngày: 2026-05-12  |  Thị trường: Việt Nam"
    c.font  = Font(color=C_WHITE, size=9, italic=True, name="Calibri")
    c.fill  = PatternFill("solid", fgColor=C_BLUE)
    c.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[2].height = 18

    # ── KPI Cards ──
    ws.row_dimensions[3].height = 8
    ws.row_dimensions[4].height = 22
    kpi_headers = ["📊 Tổng KW", "⭐ KW ưu tiên P1", "🗂 Topic Clusters",
                   "📄 Bài cần tạo", "✅ Bài đã viết", "⏳ Briefs sẵn sàng"]
    kpi_values  = ["21", "14", "6", "8", "2", "6"]
    kpi_bg      = [C_BLUE, "375623", "C55A11", C_NAVY, "375623", "BF8F00"]

    for i, (h, v, bg) in enumerate(zip(kpi_headers, kpi_values, kpi_bg), 1):
        col = get_column_letter(i)
        ws.merge_cells(f"{col}4:{col}5")
        cell = ws[f"{col}4"]
        cell.value = v
        cell.font  = Font(bold=True, color=C_WHITE, size=20, name="Calibri")
        cell.fill  = PatternFill("solid", fgColor=bg)
        cell.alignment = Alignment(horizontal="center", vertical="center")
        ws.row_dimensions[4].height = 28
        ws.row_dimensions[5].height = 28

        cell2 = ws[f"{col}6"]
        cell2.value = h
        cell2.font  = Font(bold=True, color="404040", size=9, name="Calibri")
        cell2.fill  = PatternFill("solid", fgColor=C_GRAY)
        cell2.alignment = Alignment(horizontal="center", vertical="center")
        ws.row_dimensions[6].height = 18

    ws.row_dimensions[7].height = 8

    # ── Insight Section ──
    ws.merge_cells("A8:H8")
    c = ws["A8"]
    c.value = "💡 3 INSIGHT CHIẾN LƯỢC"
    c.font  = Font(bold=True, color=C_WHITE, size=11, name="Calibri")
    c.fill  = PatternFill("solid", fgColor=C_NAVY)
    c.alignment = Alignment(horizontal="left", vertical="center",
                            indent=1)
    ws.row_dimensions[8].height = 22

    insights = [
        ("🎯 Niche thực tế: Thiết bị AV",
         "Autocomplete API xác nhận: người dùng tìm camera, micro, loa, setup — không phải app họp online. "
         "Cluster Thiết bị AV là lớn nhất và có conversion cao nhất."),
        ("🏛 Blue Ocean: B2G (Business to Government)",
         "\"Phòng họp trực tuyến chính phủ\" (KD=15) và \"phòng họp trực tuyến xã\" (KD=12) — "
         "ít cạnh tranh, demand cao theo chính sách chuyển đổi số quốc gia."),
        ("📈 Demand theo Spike sự kiện",
         "Trend đạt đỉnh 100 vào tháng 8/2025 trùng chính sách chuyển đổi số. "
         "Cần publish trước tháng 7 để bắt kịp spike tiếp theo."),
    ]
    for i, (title, desc) in enumerate(insights):
        row = 9 + i * 2
        ws.merge_cells(f"A{row}:H{row}")
        ct = ws.cell(row=row, column=1, value=title)
        ct.font  = Font(bold=True, color=C_NAVY, size=10, name="Calibri")
        ct.fill  = PatternFill("solid", fgColor=C_LBLUE)
        ct.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        ws.row_dimensions[row].height = 18

        ws.merge_cells(f"A{row+1}:H{row+1}")
        cd = ws.cell(row=row+1, column=1, value=desc)
        cd.font  = Font(color=C_DGRAY, size=9, name="Calibri")
        cd.fill  = PatternFill("solid", fgColor=C_WHITE)
        cd.alignment = Alignment(horizontal="left", vertical="center",
                                 wrap_text=True, indent=1)
        ws.row_dimensions[row+1].height = 28

    # ── Điều hướng ──
    ws.row_dimensions[16].height = 8
    ws.merge_cells("A17:H17")
    cn = ws["A17"]
    cn.value = "📁 CÁC SHEET TRONG FILE NÀY"
    cn.font  = Font(bold=True, color=C_WHITE, size=11, name="Calibri")
    cn.fill  = PatternFill("solid", fgColor=C_BLUE)
    cn.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[17].height = 20

    nav = [
        ("Keyword Strategy",   "21 từ khóa, phân loại intent, KD, cluster, ưu tiên"),
        ("Topical Map",         "8 bài viết, URL, loại trang, word count, trạng thái"),
        ("Bài Đã Hoàn Thành",  "Link đến 2 bài đã viết + 6 briefs sẵn sàng"),
        ("Lịch Publish",        "Lộ trình 4 tuần, thứ tự publish tối ưu"),
        ("Monitoring & KPI",    "Từ khóa cần track, KPI targets, alert spike"),
    ]
    for i, (sheet, desc) in enumerate(nav):
        row = 18 + i
        c1 = ws.cell(row=row, column=1, value=f"  → {sheet}")
        c1.font  = Font(bold=True, color="0563C1", size=10, name="Calibri",
                        underline="single")
        c1.fill  = PatternFill("solid", fgColor=C_WHITE)
        c1.alignment = Alignment(horizontal="left", vertical="center")
        ws.row_dimensions[row].height = 18
        ws.merge_cells(f"B{row}:H{row}")
        c2 = ws.cell(row=row, column=2, value=desc)
        c2.font  = Font(color=C_DGRAY, size=9, name="Calibri")
        c2.fill  = PatternFill("solid", fgColor=C_WHITE)

    set_col_widths(ws, [22, 22, 18, 15, 14, 16, 15, 15])

# ── Sheet 2: Keyword Strategy ─────────────────────────────────────────────────

def sheet_keywords(wb):
    ws = wb.create_sheet("Keyword Strategy")
    ws.sheet_view.showGridLines = False

    ws.merge_cells("A1:I1")
    c = ws["A1"]; c.value = "KEYWORD STRATEGY — Phòng Họp Trực Tuyến"
    c.font = Font(bold=True, color=C_WHITE, size=13, name="Calibri")
    c.fill = PatternFill("solid", fgColor=C_NAVY)
    c.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 28

    header_row(ws, 2,
        ["#", "Từ Khóa", "Relevance", "Intent", "KD (est.)",
         "Cluster", "Ưu Tiên", "URL Target", "Ghi Chú"],
        bg=C_BLUE)
    ws.row_dimensions[2].height = 20
    freeze(ws, "A3")

    keywords = [
        (1,  "phòng họp trực tuyến",                              1250, "C", 45, "Tổng quan",       "P1",  "/giai-phap/phong-hop-truc-tuyen/",          "Pillar page"),
        (2,  "phòng họp trực tuyến cần những gì",                 601,  "I", 20, "Kiến thức",       "P1",  "/giai-phap/phong-hop-truc-tuyen/can-nhung-gi/", "Entry-point phễu"),
        (3,  "phòng họp trực tuyến là gì",                        600,  "I", 18, "Kiến thức",       "P1",  "/giai-phap/phong-hop-truc-tuyen/can-nhung-gi/", "Hợp nhất vào bài trên"),
        (4,  "cách tạo phòng họp trực tuyến trên Google Meet",    601,  "I", 25, "Nền tảng",        "P1",  "/giai-phap/phong-hop-truc-tuyen/google-meet/",  ""),
        (5,  "cách tạo phòng họp trực tuyến",                     600,  "I", 22, "Hướng dẫn",       "P1",  "/giai-phap/phong-hop-truc-tuyen/google-meet/",  "Hợp nhất vào Google Meet"),
        (6,  "phòng họp trực tuyến zoom",                         600,  "N", 30, "Nền tảng",        "P1",  "/giai-phap/phong-hop-truc-tuyen/",              "Secondary KW Pillar"),
        (7,  "phòng họp trực tuyến chính phủ",                    561,  "C", 15, "Chính phủ",       "P1",  "/giai-phap/phong-hop-truc-tuyen/chinh-phu/",    "🔥 Blue Ocean B2G"),
        (8,  "phòng họp trực tuyến đẹp",                          559,  "C", 22, "Thiết kế",        "P1",  "/giai-phap/phong-hop-truc-tuyen/thiet-ke/",     ""),
        (9,  "camera phòng họp trực tuyến",                       557,  "T", 28, "Thiết bị AV",     "P1",  "/giai-phap/phong-hop-truc-tuyen/camera/",       "T-intent, conv cao"),
        (10, "micro phòng họp trực tuyến",                        556,  "T", 25, "Thiết bị AV",     "P1",  "/giai-phap/phong-hop-truc-tuyen/micro/",        ""),
        (11, "setup phòng họp trực tuyến",                        555,  "I", 20, "Thiết bị AV",     "P1",  "/giai-phap/phong-hop-truc-tuyen/setup/",        "Hub cluster AV"),
        (12, "webcam phòng họp trực tuyến",                       554,  "T", 24, "Thiết bị AV",     "P1",  "/giai-phap/phong-hop-truc-tuyen/camera/",       "Hợp nhất vào /camera/"),
        (13, "loa phòng họp trực tuyến",                          553,  "T", 23, "Thiết bị AV",     "P1",  "/giai-phap/phong-hop-truc-tuyen/can-nhung-gi/", "Secondary trong /can-nhung-gi/"),
        (14, "tạo phòng họp trực tuyến",                          552,  "T", 20, "Hướng dẫn",       "P1",  "/giai-phap/phong-hop-truc-tuyen/google-meet/",  ""),
        (15, "phòng họp trực tuyến xã",                           558,  "C", 12, "Chính phủ",       "P2",  "/giai-phap/phong-hop-truc-tuyen/chinh-phu/",    "KD thấp nhất = 12!"),
        (16, "mẫu phòng họp trực tuyến",                          550,  "C", 18, "Thiết kế",        "P2",  "/giai-phap/phong-hop-truc-tuyen/thiet-ke/",     ""),
        (17, "camera hikvision ds mego 202ptz",                   551,  "T", 15, "Thiết bị AV",     "P2",  "/giai-phap/phong-hop-truc-tuyen/camera/",       "Long-tail, conv cao"),
        (18, "cách lắp đặt phòng họp trực tuyến",                 554,  "I", 18, "Thiết kế",        "P2",  "/giai-phap/phong-hop-truc-tuyen/thiet-ke/",     ""),
        (19, "cách thiết lập phòng họp trực tuyến",               553,  "I", 20, "Thiết kế",        "P2",  "/giai-phap/phong-hop-truc-tuyen/setup/",        ""),
        (20, "làm phòng họp trực tuyến",                          551,  "I", 20, "Thiết kế",        "P2",  "/giai-phap/phong-hop-truc-tuyen/thiet-ke/",     ""),
        (21, "phòng họp là gì",                                   550,  "I", 30, "Kiến thức",       "P3",  "/giai-phap/phong-hop-truc-tuyen/can-nhung-gi/", "Hợp nhất vào /can-nhung-gi/"),
    ]

    intent_color = {"I": "D6E4F0", "C": "FFF2CC", "T": "E2EFDA", "N": "FCE4D6"}
    p_color      = {"P1": "E2EFDA", "P2": "FFF2CC", "P3": "FCE4D6"}

    for i, kw in enumerate(keywords):
        row = i + 3
        bg = C_WHITE if i % 2 == 0 else C_GRAY
        num, keyword, rel, intent, kd, cluster, prio, url, note = kw

        ws.row_dimensions[row].height = 18
        apply(ws.cell(row, 1), str(num), align="center", bg=bg)
        apply(ws.cell(row, 2), keyword, bold=(prio=="P1"), bg=bg)
        apply(ws.cell(row, 3), rel, align="center", bg=bg)
        apply(ws.cell(row, 4), intent, align="center",
              bg=intent_color.get(intent, C_WHITE), bold=True)
        # KD color: green<30, yellow 30-50, orange>50
        kd_bg = "E2EFDA" if kd < 30 else ("FFF2CC" if kd < 50 else "FCE4D6")
        apply(ws.cell(row, 5), kd, align="center", bg=kd_bg)
        apply(ws.cell(row, 6), cluster, bg=bg)
        apply(ws.cell(row, 7), prio, align="center",
              bg=p_color.get(prio, C_WHITE), bold=True,
              color="375623" if prio=="P1" else ("BF8F00" if prio=="P2" else "C55A11"))
        apply(ws.cell(row, 8), url, bg=bg, color=C_DGRAY)
        apply(ws.cell(row, 9), note, bg=bg, color=C_DGRAY, italic=True)

    set_col_widths(ws, [4, 42, 11, 8, 9, 18, 9, 48, 30])

# ── Sheet 3: Topical Map ──────────────────────────────────────────────────────

def sheet_topical(wb):
    ws = wb.create_sheet("Topical Map")
    ws.sheet_view.showGridLines = False

    ws.merge_cells("A1:J1")
    c = ws["A1"]; c.value = "TOPICAL MAP & CONTENT PLAN — 8 bài viết"
    c.font = Font(bold=True, color=C_WHITE, size=13, name="Calibri")
    c.fill = PatternFill("solid", fgColor=C_NAVY)
    c.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 28

    header_row(ws, 2,
        ["#", "Tiêu Đề Bài Viết", "URL Target", "KW Chính",
         "Intent", "Loại Trang", "Word Count", "Ưu Tiên",
         "Tháng", "Trạng Thái"],
        bg=C_BLUE)
    ws.row_dimensions[2].height = 22
    freeze(ws, "A3")

    articles = [
        (1, "Giải pháp phòng họp trực tuyến toàn diện",
         "/giai-phap/phong-hop-truc-tuyen/",
         "phòng họp trực tuyến", "C", "Pillar Page", "~3.200 từ", "P0 — Trước tiên", "T1", "✅ Đã viết"),
        (2, "Giải pháp phòng họp cho cơ quan chính phủ",
         "/giai-phap/phong-hop-truc-tuyen/chinh-phu/",
         "phòng họp trực tuyến chính phủ", "C", "Landing Page B2G", "~2.600 từ", "P1 — Blue Ocean", "T1", "✅ Đã viết"),
        (3, "Phòng họp trực tuyến cần những gì?",
         "/giai-phap/phong-hop-truc-tuyen/can-nhung-gi/",
         "phòng họp trực tuyến cần những gì", "I", "Guide", "~2.100 từ", "P1", "T1", "⏳ Brief sẵn sàng"),
        (4, "Setup phòng họp trực tuyến chuẩn chuyên nghiệp",
         "/giai-phap/phong-hop-truc-tuyen/setup/",
         "setup phòng họp trực tuyến", "I", "Guide + HowTo", "~2.000 từ", "P1", "T2", "⏳ Brief sẵn sàng"),
        (5, "Camera phòng họp trực tuyến: Hướng dẫn chọn mua",
         "/giai-phap/phong-hop-truc-tuyen/camera/",
         "camera phòng họp trực tuyến", "T", "Service/Product Page", "~1.700 từ", "P1", "T2", "⏳ Brief sẵn sàng"),
        (6, "Micro phòng họp trực tuyến: Các loại & So sánh",
         "/giai-phap/phong-hop-truc-tuyen/micro/",
         "micro phòng họp trực tuyến", "T", "Service/Product Page", "~1.500 từ", "P1", "T2", "⏳ Brief sẵn sàng"),
        (7, "Thiết kế phòng họp trực tuyến chuyên nghiệp",
         "/giai-phap/phong-hop-truc-tuyen/thiet-ke/",
         "phòng họp trực tuyến đẹp", "C", "Service + Gallery", "~2.000 từ", "P1", "T3", "⏳ Brief sẵn sàng"),
        (8, "Hướng dẫn tạo phòng họp trên Google Meet",
         "/giai-phap/phong-hop-truc-tuyen/google-meet/",
         "cách tạo phòng họp Google Meet", "I", "Tutorial/Guide", "~1.500 từ", "P1", "T3", "⏳ Brief sẵn sàng"),
    ]

    file_map = {
        1: ARTICLES / "phong-hop-truc-tuyen.md",
        2: ARTICLES / "chinh-phu.md",
        3: BRIEFS   / "can-nhung-gi.md",
        4: BRIEFS   / "setup.md",
        5: BRIEFS   / "camera.md",
        6: BRIEFS   / "micro.md",
        7: BRIEFS   / "thiet-ke.md",
        8: BRIEFS   / "google-meet.md",
    }

    for i, art in enumerate(articles):
        row = i + 3
        (num, title, url, kw, intent, ctype, wc, prio, month, status) = art
        done = "✅" in status
        bg = C_LGREEN if done else C_WHITE if i % 2 == 0 else C_GRAY

        ws.row_dimensions[row].height = 20

        apply(ws.cell(row, 1), str(num), align="center", bg=bg)

        # Title với hyperlink đến file nếu có
        fpath = file_map.get(num)
        link = fpath.as_uri() if fpath and fpath.exists() else None
        apply(ws.cell(row, 2), title, bold=done, bg=bg, link=link)

        apply(ws.cell(row, 3), url, bg=bg, color=C_DGRAY)
        apply(ws.cell(row, 4), kw, bg=bg)
        intent_c = {"I": "D6E4F0", "C": "FFF2CC", "T": "E2EFDA"}.get(intent, C_WHITE)
        apply(ws.cell(row, 5), intent, align="center", bg=intent_c, bold=True)
        apply(ws.cell(row, 6), ctype, bg=bg)
        apply(ws.cell(row, 7), wc, align="center", bg=bg)
        apply(ws.cell(row, 8), prio, bg=bg,
              bold=True,
              color="375623" if "P0" in prio or "P1" in prio else C_DGRAY)
        apply(ws.cell(row, 9), month, align="center", bg=bg)
        status_bg = C_LGREEN if done else C_LORANGE
        status_c  = "375623" if done else "C55A11"
        apply(ws.cell(row, 10), status, align="center",
              bg=status_bg, bold=True, color=status_c)

    set_col_widths(ws, [4, 44, 50, 38, 8, 22, 12, 20, 8, 18])

# ── Sheet 4: Bài Đã Hoàn Thành + Briefs ─────────────────────────────────────

def sheet_files(wb):
    ws = wb.create_sheet("Bài Đã Hoàn Thành")
    ws.sheet_view.showGridLines = False

    ws.merge_cells("A1:F1")
    c = ws["A1"]; c.value = "FILE INDEX — Bài viết & Content Briefs"
    c.font = Font(bold=True, color=C_WHITE, size=13, name="Calibri")
    c.fill = PatternFill("solid", fgColor=C_NAVY)
    c.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 28

    # ── Bài đã viết ──
    ws.merge_cells("A2:F2")
    c = ws["A2"]; c.value = "✅  BÀI VIẾT ĐÃ HOÀN THÀNH (2/8)"
    c.font = Font(bold=True, color=C_WHITE, size=10, name="Calibri")
    c.fill = PatternFill("solid", fgColor="375623")
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[2].height = 20

    header_row(ws, 3, ["#", "Tiêu Đề", "KW Chính", "Word Count", "URL Target", "Mở File"],
               bg="4E7A4B")
    ws.row_dimensions[3].height = 18

    done_files = [
        (1, "Giải pháp phòng họp trực tuyến toàn diện (PILLAR)",
         "phòng họp trực tuyến", "~3.200 từ",
         "/giai-phap/phong-hop-truc-tuyen/",
         ARTICLES / "phong-hop-truc-tuyen.md"),
        (2, "Giải pháp phòng họp cho cơ quan chính phủ",
         "phòng họp trực tuyến chính phủ", "~2.600 từ",
         "/giai-phap/phong-hop-truc-tuyen/chinh-phu/",
         ARTICLES / "chinh-phu.md"),
    ]
    for i, (num, title, kw, wc, url, fpath) in enumerate(done_files):
        row = 4 + i
        ws.row_dimensions[row].height = 20
        apply(ws.cell(row, 1), str(num), align="center", bg=C_LGREEN)
        apply(ws.cell(row, 2), title, bold=True, bg=C_LGREEN)
        apply(ws.cell(row, 3), kw, bg=C_LGREEN)
        apply(ws.cell(row, 4), wc, align="center", bg=C_LGREEN)
        apply(ws.cell(row, 5), url, bg=C_LGREEN)
        link = fpath.as_uri() if fpath.exists() else None
        apply(ws.cell(row, 6), "📂 Mở file →", bg=C_LGREEN, link=link,
              align="center", bold=True)

    # ── Briefs sẵn sàng ──
    ws.row_dimensions[7].height = 8
    ws.merge_cells("A8:F8")
    c = ws["A8"]; c.value = "⏳  CONTENT BRIEFS SẴN SÀNG ĐỂ VIẾT (6/8)"
    c.font = Font(bold=True, color=C_WHITE, size=10, name="Calibri")
    c.fill = PatternFill("solid", fgColor="BF8F00")
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[8].height = 20

    header_row(ws, 9, ["#", "Tiêu Đề", "KW Chính", "Word Count Target", "URL Target", "Mở Brief"],
               bg="806000")
    ws.row_dimensions[9].height = 18

    brief_files = [
        (3, "Phòng họp trực tuyến cần những gì?",
         "phòng họp trực tuyến cần những gì", "~2.100 từ",
         "/giai-phap/phong-hop-truc-tuyen/can-nhung-gi/",
         BRIEFS / "can-nhung-gi.md"),
        (4, "Setup phòng họp trực tuyến chuẩn chuyên nghiệp",
         "setup phòng họp trực tuyến", "~2.000 từ",
         "/giai-phap/phong-hop-truc-tuyen/setup/",
         BRIEFS / "setup.md"),
        (5, "Camera phòng họp trực tuyến: Hướng dẫn chọn mua",
         "camera phòng họp trực tuyến", "~1.700 từ",
         "/giai-phap/phong-hop-truc-tuyen/camera/",
         BRIEFS / "camera.md"),
        (6, "Micro phòng họp trực tuyến: Các loại & So sánh",
         "micro phòng họp trực tuyến", "~1.500 từ",
         "/giai-phap/phong-hop-truc-tuyen/micro/",
         BRIEFS / "micro.md"),
        (7, "Thiết kế phòng họp trực tuyến chuyên nghiệp",
         "phòng họp trực tuyến đẹp", "~2.000 từ",
         "/giai-phap/phong-hop-truc-tuyen/thiet-ke/",
         BRIEFS / "thiet-ke.md"),
        (8, "Hướng dẫn tạo phòng họp trên Google Meet",
         "cách tạo phòng họp Google Meet", "~1.500 từ",
         "/giai-phap/phong-hop-truc-tuyen/google-meet/",
         BRIEFS / "google-meet.md"),
    ]
    for i, (num, title, kw, wc, url, fpath) in enumerate(brief_files):
        row = 10 + i
        bg = C_WHITE if i % 2 == 0 else C_GRAY
        ws.row_dimensions[row].height = 20
        apply(ws.cell(row, 1), str(num), align="center", bg=bg)
        apply(ws.cell(row, 2), title, bg=bg)
        apply(ws.cell(row, 3), kw, bg=bg)
        apply(ws.cell(row, 4), wc, align="center", bg=bg)
        apply(ws.cell(row, 5), url, bg=bg)
        link = fpath.as_uri() if fpath.exists() else None
        apply(ws.cell(row, 6), "📂 Mở brief →", bg=bg, link=link,
              align="center", bold=bool(link))

    # ── Other outputs ──
    ws.row_dimensions[17].height = 8
    ws.merge_cells("A18:F18")
    c = ws["A18"]; c.value = "📋  OUTPUT KHÁC"
    c.font = Font(bold=True, color=C_WHITE, size=10, name="Calibri")
    c.fill = PatternFill("solid", fgColor=C_BLUE)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[18].height = 20

    others = [
        ("Keyword Strategy", OUTPUT / "keyword_strategy.md"),
        ("Topical Map",       OUTPUT / "topical_map.md"),
        ("Audit Report",      OUTPUT / "audit_report.md"),
        ("Monitoring Report", REPORTS / "report_2026-05-12.md"),
    ]
    header_row(ws, 19, ["#", "Loại File", "", "", "Đường Dẫn", "Mở File"],
               bg=C_BLUE)
    ws.row_dimensions[19].height = 18
    for i, (label, fpath) in enumerate(others):
        row = 20 + i
        bg = C_WHITE if i % 2 == 0 else C_GRAY
        ws.row_dimensions[row].height = 18
        apply(ws.cell(row, 1), str(i+1), align="center", bg=bg)
        ws.merge_cells(f"B{row}:D{row}")
        apply(ws.cell(row, 2), label, bold=True, bg=bg)
        apply(ws.cell(row, 5), str(fpath), bg=bg, color=C_DGRAY)
        link = fpath.as_uri() if fpath.exists() else None
        apply(ws.cell(row, 6), "📂 Mở →", bg=bg, link=link,
              align="center", bold=bool(link))

    set_col_widths(ws, [4, 46, 36, 16, 50, 16])

# ── Sheet 5: Lịch Publish ─────────────────────────────────────────────────────

def sheet_schedule(wb):
    ws = wb.create_sheet("Lịch Publish")
    ws.sheet_view.showGridLines = False

    ws.merge_cells("A1:H1")
    c = ws["A1"]; c.value = "LỊCH TRIỂN KHAI PUBLISH — 4 Tuần"
    c.font = Font(bold=True, color=C_WHITE, size=13, name="Calibri")
    c.fill = PatternFill("solid", fgColor=C_NAVY)
    c.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 28

    header_row(ws, 2,
        ["Tuần", "Bài Viết", "URL", "KW Target", "Loại", "Lý Do Ưu Tiên", "Việc cần làm trước", "Trạng Thái"],
        bg=C_BLUE)
    ws.row_dimensions[2].height = 22
    freeze(ws, "A3")

    schedule = [
        ("Tuần 1\n(Nền tảng)", "Pillar: Giải pháp phòng họp trực tuyến toàn diện",
         "/phong-hop-truc-tuyen/", "phòng họp trực tuyến",
         "Pillar", "Publish trước — nền tảng nhận link từ 7 cluster pages",
         "Submit sitemap, thêm link từ homepage/menu", "✅ Bài đã viết"),

        ("Tuần 1\n(Blue Ocean)", "Giải pháp phòng họp cho cơ quan chính phủ",
         "/chinh-phu/", "phòng họp trực tuyến chính phủ",
         "Landing Page B2G", "KD=15, ít cạnh tranh — có thể rank top 3 trong 4–8 tuần",
         "Link từ Pillar page → /chinh-phu/", "✅ Bài đã viết"),

        ("Tuần 2\n(Phễu)", "Phòng họp trực tuyến cần những gì?",
         "/can-nhung-gi/", "phòng họp trực tuyến cần những gì",
         "Guide", "Entry-point phễu — dẫn traffic informational vào",
         "Viết bài từ brief /briefs/can-nhung-gi.md", "⏳ Brief sẵn sàng"),

        ("Tuần 2\n(Hub AV)", "Setup phòng họp trực tuyến chuẩn chuyên nghiệp",
         "/setup/", "setup phòng họp trực tuyến",
         "Guide + HowTo", "Hub cluster AV — link tới camera, micro, loa",
         "Viết bài từ brief /briefs/setup.md", "⏳ Brief sẵn sàng"),

        ("Tuần 3\n(AV Trans.)", "Camera phòng họp trực tuyến",
         "/camera/", "camera phòng họp trực tuyến",
         "Service Page", "T-intent, conversion cao nhất",
         "Viết bài từ brief /briefs/camera.md", "⏳ Brief sẵn sàng"),

        ("Tuần 3\n(AV Trans.)", "Micro phòng họp trực tuyến",
         "/micro/", "micro phòng họp trực tuyến",
         "Service Page", "T-intent, tăng tín hiệu cho cluster AV",
         "Viết bài từ brief /briefs/micro.md", "⏳ Brief sẵn sàng"),

        ("Tuần 4\n(Hoàn thiện)", "Thiết kế phòng họp trực tuyến chuyên nghiệp",
         "/thiet-ke/", "phòng họp trực tuyến đẹp",
         "Service + Gallery", "Commercial intent, phủ kín cluster Thiết kế",
         "Viết bài từ brief /briefs/thiet-ke.md", "⏳ Brief sẵn sàng"),

        ("Tuần 4\n(Hoàn thiện)", "Hướng dẫn tạo phòng họp trên Google Meet",
         "/google-meet/", "cách tạo phòng họp Google Meet",
         "Tutorial", "I-intent, dẫn vào phễu từ người mới tìm hiểu",
         "Viết bài từ brief /briefs/google-meet.md", "⏳ Brief sẵn sàng"),
    ]

    week_bg = ["D6E4F0", "D6E4F0", "E2EFDA", "E2EFDA",
               "FFF2CC", "FFF2CC", "FCE4D6", "FCE4D6"]

    for i, row_data in enumerate(schedule):
        row = i + 3
        week, title, url, kw, ctype, reason, todo, status = row_data
        bg = week_bg[i]
        ws.row_dimensions[row].height = 36

        c1 = ws.cell(row, 1, value=week)
        c1.font = Font(bold=True, color=C_NAVY, size=9, name="Calibri")
        c1.fill = PatternFill("solid", fgColor=bg)
        c1.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        from openpyxl.styles import Border as B, Side as S
        thin = S(style="thin", color="D9D9D9")
        c1.border = B(left=thin, right=thin, top=thin, bottom=thin)

        apply(ws.cell(row, 2), title, bold=True, bg=bg, wrap=True)
        apply(ws.cell(row, 3), url, bg=bg)
        apply(ws.cell(row, 4), kw, bg=bg)
        apply(ws.cell(row, 5), ctype, bg=bg, align="center")
        apply(ws.cell(row, 6), reason, bg=bg, wrap=True, color=C_DGRAY, italic=True)
        apply(ws.cell(row, 7), todo, bg=bg, wrap=True)
        done = "✅" in status
        apply(ws.cell(row, 8), status, align="center",
              bg=C_LGREEN if done else C_LORANGE,
              bold=True,
              color="375623" if done else "C55A11")

    # Post-publish actions
    ws.row_dimensions[12].height = 10
    ws.merge_cells("A13:H13")
    c = ws["A13"]; c.value = "📌  SAU KHI PUBLISH ĐỦ 8 BÀI — Việc làm tiếp theo"
    c.font = Font(bold=True, color=C_WHITE, size=10, name="Calibri")
    c.fill = PatternFill("solid", fgColor=C_NAVY)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[13].height = 20

    post = [
        "1. Kiểm tra tất cả internal links hoạt động đúng (8 bài → cross-link nhau)",
        "2. Submit sitemap.xml mới lên Google Search Console",
        "3. Kiểm tra Core Web Vitals (LCP <2.5s, CLS <0.1) cho từng trang",
        "4. Theo dõi Google Search Console sau 2–4 tuần để xem impression đầu tiên",
        "5. Tháng 7/2026: Update tất cả bài viết để bắt kịp demand spike tháng 8",
    ]
    for i, text in enumerate(post):
        row = 14 + i
        ws.merge_cells(f"A{row}:H{row}")
        c = ws.cell(row, 1, value=text)
        c.font = Font(color=C_DGRAY, size=9, name="Calibri")
        c.fill = PatternFill("solid", fgColor=C_WHITE if i%2==0 else C_GRAY)
        c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
        ws.row_dimensions[row].height = 16

    set_col_widths(ws, [14, 40, 42, 36, 16, 40, 42, 18])

# ── Sheet 6: Monitoring ───────────────────────────────────────────────────────

def sheet_monitor(wb):
    ws = wb.create_sheet("Monitoring & KPI")
    ws.sheet_view.showGridLines = False

    ws.merge_cells("A1:I1")
    c = ws["A1"]; c.value = "MONITORING PLAN & KPI — dsg-tech.com"
    c.font = Font(bold=True, color=C_WHITE, size=13, name="Calibri")
    c.fill = PatternFill("solid", fgColor=C_NAVY)
    c.alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 28

    # Keyword tracking table
    ws.merge_cells("A2:I2")
    c = ws["A2"]; c.value = "📊  TỪ KHÓA CẦN TRACK (cập nhật hàng tháng)"
    c.font = Font(bold=True, color=C_WHITE, size=10, name="Calibri")
    c.fill = PatternFill("solid", fgColor=C_BLUE)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[2].height = 20

    header_row(ws, 3,
        ["#", "Từ Khóa", "URL Target", "KD", "Ranking\nHiện tại",
         "Target\n3 tháng", "Target\n6 tháng", "Tháng 1\n(Baseline)", "Ghi Chú"],
        bg=C_BLUE)
    ws.row_dimensions[3].height = 28

    tracking = [
        (1,  "phòng họp trực tuyến",                          "/phong-hop-truc-tuyen/",  45, "N/A", "Top 10", "Top 5",  "0",  "Pillar — quan trọng nhất"),
        (2,  "phòng họp trực tuyến chính phủ",                "/chinh-phu/",             15, "N/A", "Top 5",  "Top 3",  "0",  "🔥 Blue Ocean — track sát"),
        (3,  "phòng họp trực tuyến cần những gì",             "/can-nhung-gi/",           20, "N/A", "Top 5",  "Top 3",  "0",  "Entry-point phễu"),
        (4,  "setup phòng họp trực tuyến",                    "/setup/",                 20, "N/A", "Top 5",  "Top 3",  "0",  "Hub AV cluster"),
        (5,  "camera phòng họp trực tuyến",                   "/camera/",                28, "N/A", "Top 10", "Top 5",  "0",  "T-intent cao"),
        (6,  "micro phòng họp trực tuyến",                    "/micro/",                 25, "N/A", "Top 10", "Top 5",  "0",  ""),
        (7,  "phòng họp trực tuyến đẹp",                      "/thiet-ke/",              22, "N/A", "Top 10", "Top 5",  "0",  ""),
        (8,  "cách tạo phòng họp trực tuyến trên Google Meet","/google-meet/",           25, "N/A", "Top 10", "Top 5",  "0",  ""),
        (9,  "phòng họp trực tuyến xã",                       "/chinh-phu/",             12, "N/A", "Top 3",  "Top 1",  "0",  "🔥 KD thấp nhất = 12"),
        (10, "phòng họp trực tuyến zoom",                     "/phong-hop-truc-tuyen/",  30, "N/A", "Top 10", "Top 5",  "0",  "Secondary Pillar"),
    ]
    for i, row_data in enumerate(tracking):
        row = 4 + i
        num, kw, url, kd, curr, t3, t6, base, note = row_data
        bg = C_WHITE if i % 2 == 0 else C_GRAY
        ws.row_dimensions[row].height = 18
        apply(ws.cell(row, 1), str(num), align="center", bg=bg)
        apply(ws.cell(row, 2), kw, bold=(kd<=15), bg=bg,
              color=C_NAVY if kd<=15 else C_DGRAY)
        apply(ws.cell(row, 3), url, bg=bg)
        kd_bg = "E2EFDA" if kd<30 else ("FFF2CC" if kd<50 else "FCE4D6")
        apply(ws.cell(row, 4), kd, align="center", bg=kd_bg)
        apply(ws.cell(row, 5), curr, align="center", bg=bg, color="888888")
        apply(ws.cell(row, 6), t3, align="center", bg="FFF2CC", bold=True)
        apply(ws.cell(row, 7), t6, align="center", bg=C_LGREEN, bold=True, color="375623")
        apply(ws.cell(row, 8), base, align="center", bg=bg)
        apply(ws.cell(row, 9), note, bg=bg, italic=True, color=C_DGRAY)

    # KPI table
    ws.row_dimensions[15].height = 10
    ws.merge_cells("A16:I16")
    c = ws["A16"]; c.value = "🎯  KPI DASHBOARD"
    c.font = Font(bold=True, color=C_WHITE, size=10, name="Calibri")
    c.fill = PatternFill("solid", fgColor=C_NAVY)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[16].height = 20

    header_row(ws, 17,
        ["KPI", "Baseline\n(Tháng 1)", "Target\nTháng 3", "Target\nTháng 6",
         "Đo bằng", "", "", "", ""],
        bg=C_BLUE)
    ws.row_dimensions[17].height = 28

    kpis = [
        ("Organic sessions/tháng",   "0 (nội dung mới)", "200–500",    "1.000–2.000", "Google Analytics"),
        ("Từ khóa trong top 10",      "0",                "3–5",         "6–8",          "Google Search Console"),
        ("Từ khóa trong top 3",       "0",                "1–2",         "3–4",          "Search Console / SerpAPI"),
        ("Average position (10 KW)",  "N/A",              "15–25",       "8–15",         "Search Console"),
        ("Backlinks về cluster",      "0",                "5–10",        "15–30",        "Ahrefs / Search Console"),
        ("Leads từ organic",          "0/tháng",          "2–5/tháng",   "10–20/tháng",  "CRM / Contact form"),
    ]
    for i, (kpi, base, t3, t6, tool) in enumerate(kpis):
        row = 18 + i
        bg = C_WHITE if i % 2 == 0 else C_GRAY
        ws.row_dimensions[row].height = 20
        apply(ws.cell(row, 1), kpi, bold=True, bg=bg)
        apply(ws.cell(row, 2), base, align="center", bg=bg, color="888888")
        apply(ws.cell(row, 3), t3, align="center", bg="FFF2CC", bold=True)
        apply(ws.cell(row, 4), t6, align="center", bg=C_LGREEN, bold=True, color="375623")
        ws.merge_cells(f"E{row}:I{row}")
        apply(ws.cell(row, 5), tool, bg=bg, italic=True, color=C_DGRAY)

    # Spike alert
    ws.row_dimensions[25].height = 10
    ws.merge_cells("A26:I26")
    c = ws["A26"]; c.value = "⚡  SPIKE ALERT — Cần hành động trước tháng 7"
    c.font = Font(bold=True, color=C_WHITE, size=10, name="Calibri")
    c.fill = PatternFill("solid", fgColor="C55A11")
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[26].height = 20

    alerts = [
        "Tháng 8/2025: Demand đạt đỉnh 100 (spike từ chính sách chuyển đổi số chính phủ)",
        "→ Tháng 7/2026: Cập nhật tất cả bài viết, thêm nội dung mới nhất về chính sách",
        "→ Monitor Google Search Console hàng ngày trong tháng 8",
        "→ Khi có query mới xuất hiện → tạo bài mới ngay trong tuần đó",
    ]
    for i, text in enumerate(alerts):
        row = 27 + i
        ws.merge_cells(f"A{row}:I{row}")
        c = ws.cell(row, 1, value=text)
        c.font = Font(color=C_DGRAY if i > 0 else "C55A11",
                      size=9, bold=(i==0), name="Calibri")
        c.fill = PatternFill("solid", fgColor=C_LORANGE if i > 0 else "FCE4D6")
        c.alignment = Alignment(horizontal="left", vertical="center", indent=2)
        ws.row_dimensions[row].height = 16

    set_col_widths(ws, [38, 18, 14, 14, 28, 10, 10, 10, 15])

# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    wb = Workbook()
    sheet_tong_quan(wb)
    sheet_keywords(wb)
    sheet_topical(wb)
    sheet_files(wb)
    sheet_schedule(wb)
    sheet_monitor(wb)

    out = OUTPUT / "seo_plan_dsg-tech_phong-hop-truc-tuyen.xlsx"
    wb.save(str(out))
    print(f"✅ Đã tạo: {out}")
    return str(out)

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    path = main()
    print(f"📂 Mở file: {path}")
