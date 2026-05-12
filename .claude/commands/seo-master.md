# Master Agent: Full SEO Pipeline

Chạy toàn bộ pipeline SEO theo thứ tự: Research → Architect → Write → Optimize → Monitor.

## Hướng dẫn sử dụng

**Cú pháp:** `/seo-master --niche "..." --keywords "kw1,kw2" --domain "domain.com"`

**Đầu vào (từ $ARGUMENTS):**
- `--niche`: Ngành/chủ đề chính (bắt buộc)
- `--keywords`: Seed keywords, cách nhau bởi dấu phẩy (bắt buộc)
- `--domain`: Domain cần SEO (bắt buộc)
- `--market`: Thị trường (mặc định: vn)
- `--no-write`: Bỏ qua bước viết bài (tuỳ chọn)

## Quy trình thực hiện

### Bước 1: Chạy Master Agent Python

Yêu cầu user chạy lệnh sau:

```bash
cd "D:\Claude Code\.claude\seo-workspace"
python main.py full $ARGUMENTS
```

Python sẽ chạy tuần tự 5 sub-agents và tạo ra tất cả prompt files.

---

### Bước 2: Sub-Agent 1 — Keyword Research

Đọc `output/prompts/researcher_input.md` → xử lý theo skill `keyword-research`, `serp-analysis`, `competitor-analysis`.

Lưu kết quả → `output/keyword_strategy.md`

---

### Bước 3: Sub-Agent 2 — Architect

Đọc `output/prompts/architect_input.md` → xử lý theo skill `topical-map-builder`, `topic-cluster-planner`, `content-brief-generator`.

Lưu kết quả → `output/topical_map.md` + `output/briefs/*.md`

---

### Bước 4: Sub-Agent 5 — Content Writer

Với mỗi `output/prompts/writer_input_*.md` → xử lý theo skill `content-writer`.

Lưu kết quả → `output/articles/[slug].md`

---

### Bước 5: Sub-Agent 3 — Optimizer

Đọc `output/prompts/optimizer_input.md` → xử lý theo skill `on-page-optimizer`, `technical-seo-audit`.

Lưu kết quả → `output/audit_report.md`

---

### Bước 6: Sub-Agent 4 — Monitor

Đọc `output/prompts/monitor_input.md` → xử lý theo skill `rank-tracker`, `algorithm-update-monitor`, `seo-report-generator`.

Lưu kết quả → `output/reports/report_[date].md`

---

### Bước 7: Tóm tắt pipeline

Sau khi hoàn thành tất cả bước, cung cấp summary:

```
✅ Pipeline hoàn thành cho: [niche] / [domain]

📁 Output files:
- output/keyword_strategy.md   — Chiến lược từ khóa
- output/topical_map.md        — Topical map 3 cấp
- output/briefs/               — Content briefs ([N] files)
- output/articles/             — Bài viết hoàn chỉnh ([N] files)
- output/audit_report.md       — SEO audit report
- output/reports/report_*.md   — Ranking report

📌 Next steps:
1. Review và publish articles trong output/articles/
2. Fix critical issues trong audit_report.md
3. Chạy lại /seo-monitor sau 2 tuần để track kết quả
```
