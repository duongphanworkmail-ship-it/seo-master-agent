# Sub-Agent 5: SEO Content Writer

Chạy Sub-Agent 5 để viết bài SEO hoàn chỉnh từ content brief — chuẩn E-E-A-T, tối ưu on-page.

**Yêu cầu trước:** `/seo-architect` phải chạy xong và có `output/briefs/*.md`.

## Hướng dẫn sử dụng

**Cú pháp:**
- Viết 1 bài: `/seo-write --brief output/briefs/[slug].md`
- Viết tất cả: `/seo-write --all`
- Cải thiện bài có sẵn: `/seo-write --improve output/articles/[slug].md`

**Đầu vào (từ $ARGUMENTS):**
- `--brief [path]`: Path đến 1 content brief cụ thể
- `--all`: Viết tất cả briefs trong `output/briefs/`
- `--improve [path]`: Cải thiện bài viết có sẵn (cần feedback)

## Quy trình thực hiện

### Bước 1: Chạy Python agent

Yêu cầu user chạy lệnh sau:

```bash
cd "D:\Claude Code\.claude\seo-workspace"
python main.py write $ARGUMENTS
```

Python sẽ tạo ra `output/prompts/writer_input_[slug].md` cho mỗi bài cần viết.

### Bước 2: Viết từng bài

Với mỗi file prompt trong `output/prompts/writer_input_*.md`:

1. Đọc file prompt
2. Áp dụng skill `content-writer` (từ `skills/content-writer.md`):
   - Viết intro với hook mạnh (≤150 từ)
   - Viết body theo outline H2/H3 (400-600 từ/section)
   - Thêm E-E-A-T signals: ví dụ thực tế, cite nguồn, balanced view
   - Thêm FAQ section nếu có PAA questions
   - Viết conclusion + CTA rõ ràng
3. Tự chấm SEO Score (0-10) theo checklist trong skill

### Bước 3: Lưu kết quả

Lưu mỗi bài vào `D:\Claude Code\.claude\seo-workspace\output\articles\[slug].md` với đầy đủ frontmatter:

```markdown
---
title: "..."
description: "..."
slug: "..."
target_keyword: "..."
secondary_keywords: ["...", "..."]
word_count_estimate: ~XXXX từ
schema: Article
seo_score: X/10
---

# [H1]

[Nội dung bài viết hoàn chỉnh...]
```

**Sau khi xong** → Chạy `/seo-optimize --domain [domain]` để audit on-page.
