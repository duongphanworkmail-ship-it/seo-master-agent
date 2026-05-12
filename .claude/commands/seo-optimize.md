# Sub-Agent 3: SEO Optimizer

Chạy Sub-Agent 3 để audit on-page và technical SEO cho domain — phát hiện lỗi và đề xuất cải thiện.

## Hướng dẫn sử dụng

**Cú pháp:** `/seo-optimize --domain "domain.com"`

**Đầu vào (từ $ARGUMENTS):**
- `--domain`: Domain cần audit (bắt buộc)
- `--url`: Audit 1 URL cụ thể thay vì toàn domain (tuỳ chọn)

## Quy trình thực hiện

### Bước 1: Chạy Python agent

Yêu cầu user chạy lệnh sau:

```bash
cd "D:\Claude Code\.claude\seo-workspace"
python main.py optimize $ARGUMENTS
```

Python sẽ:
- Load các bài viết từ `output/articles/`
- Load standards: `standards/on-page-seo-standards.md` + `standards/technical-seo-checklist.md`
- Tạo `output/prompts/optimizer_input.md`

### Bước 2: Đọc và xử lý prompt

Đọc file `D:\Claude Code\.claude\seo-workspace\output\prompts\optimizer_input.md`.

Áp dụng skill `on-page-optimizer` (từ `skills/on-page-optimizer.md`) để audit:
1. Title tag & meta description (có keyword, đúng độ dài)
2. Heading structure (H1-H6, keyword placement)
3. Keyword density (tự nhiên, không nhồi nhét)
4. Internal linking (anchor text, liên kết đến/từ hub pages)
5. Image alt text
6. URL structure
7. Content quality & E-E-A-T signals
8. Schema markup
9. Page speed hints

Áp dụng skill `technical-seo-audit` (từ `skills/technical-seo-audit.md`) để kiểm tra:
- Crawlability & indexing (robots.txt, sitemap, noindex)
- Core Web Vitals targets (LCP <2.5s, FID <100ms, CLS <0.1)
- Mobile-friendliness
- HTTPS & canonical tags
- Duplicate content & redirect chains
- Structured data errors

### Bước 3: Lưu kết quả

Lưu audit report vào `D:\Claude Code\.claude\seo-workspace\output\audit_report.md`:

```markdown
# SEO Audit Report: [domain]
Date: [ngày]

## Executive Summary
Score tổng thể: X/100

## On-Page Audit
### 🔴 Critical Issues (cần fix ngay)
...
### 🟡 Warnings (nên fix)
...
### 🟢 Good (đang tốt)
...

## Technical SEO Audit
...

## Quick Wins (Top 5 việc làm ngay để tăng traffic)
1. ...

## Roadmap cải thiện (4 tuần)
...
```

**Sau khi xong** → Chạy `/seo-monitor --domain [domain] --keywords "kw1,kw2"` để theo dõi thứ hạng.
